#!/usr/bin/env python3
"""Collecte les pages de sources.yaml en instantanés datés. Spécification : docs/OUTILS.md."""
import argparse
import datetime
import hashlib
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zoneinfo
from html.parser import HTMLParser
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent.parent
ESSAIS, PAUSE, DELAI = 3, 10, 30
IGNORES = {"script", "style", "noscript", "svg", "template"}


class Deplacee(Exception):
    def __init__(self, adresse):
        super().__init__(adresse)
        self.adresse = adresse


class RedirectionMemeDomaine(urllib.request.HTTPRedirectHandler):
    """Suit une redirection sur le même domaine ; s'arrête si elle mène ailleurs."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if urllib.parse.urlsplit(newurl).hostname != urllib.parse.urlsplit(req.full_url).hostname:
            raise Deplacee(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OUVREUR = urllib.request.build_opener(RedirectionMemeDomaine)


class Texte(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cache, self.lignes = 0, []

    def handle_starttag(self, tag, attrs):
        if tag in IGNORES:
            self.cache += 1

    def handle_endtag(self, tag):
        if tag in IGNORES and self.cache:
            self.cache -= 1

    def handle_data(self, data):
        mots = " ".join(data.split())
        if mots and not self.cache:
            self.lignes.append(mots)


def texte_de(html):
    p = Texte()
    p.feed(html)
    return "\n".join(p.lignes) + "\n"


def semaine_courante():
    a, s, _ = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Paris")).isocalendar()
    return f"{a}-S{s:02d}"


def lire(url, pause):
    """Renvoie (code HTTP, html). Lève Deplacee, ou la dernière erreur après ESSAIS essais."""
    for essai in range(ESSAIS):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "claude-radar/0.1"})
            with OUVREUR.open(req, timeout=DELAI) as r:
                return r.status, r.read().decode(r.headers.get_content_charset() or "utf-8", "replace")
        except Deplacee:
            raise
        except Exception:
            if essai == ESSAIS - 1:
                raise
            time.sleep(pause)


def precedent(racine, semaine, ident):
    """Le dernier instantané de la source avant cette semaine, ou None."""
    for d in sorted((p for p in racine.iterdir() if p.is_dir() and p.name < semaine), reverse=True):
        if (d / f"{ident}.md").exists():
            return d / f"{ident}.md"
    return None


def chemin_lisible(chemin):
    return str(chemin.relative_to(RACINE)) if chemin.is_relative_to(RACINE) else str(chemin)


def corps(chemin):
    """Le texte d'un instantané, sans son en-tête."""
    return chemin.read_text(encoding="utf-8").split("\n---\n", 1)[1]


def collecter_source(src, dossier, racine, semaine, pause):
    ident, url = src["id"], src["url"]
    cible = dossier / f"{ident}.md"
    if cible.exists():
        return {"statut": "collectee", "adresse": url, "instantane": chemin_lisible(cible), "note": "déjà présent, non relu"}
    # Pages suivantes : seulement si sources.yaml les déclare (clé `pages`).
    adresses = [url] + [f"{url}{'&' if '?' in url else '?'}page={k}" for k in range(2, int(src.get("pages", 1)) + 1)]
    textes = []
    try:
        for a in adresses:
            code, html = lire(a, pause)
            textes.append(texte_de(html))
    except Deplacee as e:
        return {"statut": "deplacee", "adresse": url, "nouvelle_adresse": e.adresse}
    except Exception as e:
        return {"statut": "injoignable", "adresse": url, "erreur": f"{type(e).__name__}: {e}"}
    texte = "".join(textes)
    avant = precedent(racine, semaine, ident)
    if avant and len(texte) < len(corps(avant)) / 2:
        return {"statut": "tronquee", "adresse": url, "taille": len(texte), "taille_precedente": len(corps(avant))}
    entete = {
        "adresse": url,
        "pages": len(adresses),
        "collecte_le": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "code_http": code,
        "methode": "script",
        "sha256": hashlib.sha256(texte.encode("utf-8")).hexdigest(),
    }
    with open(cible, "x", encoding="utf-8") as f:  # "x" : jamais réécrire un instantané
        f.write("---\n" + yaml.safe_dump(entete, sort_keys=False, allow_unicode=True) + "---\n" + texte)
    return {"statut": "collectee", "adresse": url, "code_http": code, "instantane": chemin_lisible(cible)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--semaine", default=semaine_courante())
    ap.add_argument("--sources", type=Path, default=RACINE / "sources.yaml")
    ap.add_argument("--racine", type=Path, default=RACINE / "data" / "snapshots")
    ap.add_argument("--pause", type=float, default=PAUSE, help=argparse.SUPPRESS)
    args = ap.parse_args(argv)

    sources = yaml.safe_load(args.sources.read_text(encoding="utf-8"))["sources"]
    dossier = args.racine / args.semaine
    dossier.mkdir(parents=True, exist_ok=True)
    rapport = {"semaine": args.semaine, "sources": {}}
    for src in sources:
        r = collecter_source(src, dossier, args.racine, args.semaine, args.pause)
        rapport["sources"][src["id"]] = r
        print(f"{src['id']}: {r['statut']}", file=sys.stderr)
    (dossier / "_collecte.json").write_text(json.dumps(rapport, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
