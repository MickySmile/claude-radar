#!/usr/bin/env python3
"""Contrôle le graphe et les contenus selon les règles C1 à C17 de docs/OUTILS.md.

Usage : python3 scripts/controler.py [racine]
Affiche une ligne par écart (code, fichier, message) ; sort avec 1 s'il y en a un.
"""
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

import yaml

NON_PRECISE = "non précisé"  # CLAUDE.md : ce qui manque s'écrit « non précisé »
TYPES_NOTION = {"produit", "fonction", "surface", "modele", "offre", "regle", "ligne"}
STADES = {"annoncee", "apercu-de-recherche", "beta", "disponible", "depreciee", "retiree"}
ETATS = {"actif", "herite", "deprecie", "retire"}
COMPTES = {"Individual", "Team", "Enterprise", "API"}
NIVEAUX = {"decouverte", "pratique", "expert"}
PUBLIES = {"vert", "valide"}
CONSTATE = object()  # le stade est celui de la note : rien à recalculer
# Type d'événement -> stade ou état résultant ; None : inchangé ou sans stade.
TYPES_EVENEMENT = {
    "notion-constatee": CONSTATE, "notion-retablie": CONSTATE,
    "notion-annoncee": "annoncee", "notion-ouverte-en-apercu": "apercu-de-recherche",
    "notion-passee-en-beta": "beta", "notion-generalisee": "disponible",
    "notion-depreciee": "depreciee", "notion-retiree": "retiree",
    "modele-lance": "actif", "modele-herite": "herite",
    "modele-deprecie": "deprecie", "modele-retire": "retire",
    # shortcut: evenement-corrige et evenement-annule comptent comme « inchangé » ;
    # à recalculer sans l'événement visé quand le gabarit dira comment le viser.
    **{t: None for t in (
        "disponibilite-etendue", "notion-modifiee", "notion-renommee", "notion-absorbee",
        "acces-suspendu", "acces-retabli", "offre-creee", "offre-modifiee", "offre-supprimee",
        "limite-modifiee", "tarif-modifie", "regle-mise-a-jour",
        "evenement-corrige", "evenement-annule")},
}
class TexteSeulement(yaml.SafeLoader):
    pass


TexteSeulement.yaml_implicit_resolvers = {
    k: [r for r in v if r[0] != "tag:yaml.org,2002:timestamp"]
    for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()}
LIEN = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")


def lire(chemin):
    texte = chemin.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n?(.*)", texte, re.S)
    if not m:
        return {}, texte
    # Dates lues comme texte : une date impossible (2026-13-45) devient un écart, pas un plantage.
    try:
        meta = yaml.load(m.group(1), Loader=TexteSeulement)
    except yaml.YAMLError:
        meta = {}  # shortcut: en-tête illisible, seuls les liens sont contrôlés ; ajouter un code dédié si cela arrive
    return (meta if isinstance(meta, dict) else {}), m.group(2)


def jour(valeur):
    if isinstance(valeur, date):
        return valeur
    try:
        return date.fromisoformat(str(valeur))
    except ValueError:
        return None


def lignes(corps, verbe):
    return [l.split("::", 1)[1].strip() for l in corps.splitlines() if l.strip().startswith(verbe + "::")]


def cible(texte):
    m = LIEN.search(str(texte or ""))
    return m.group(1).strip() if m else None


def section(corps, titre):
    m = re.search(rf"^## {titre}\s*\n(.*?)(?=^## |\Z)", corps, re.S | re.M)
    return m.group(1).strip() if m else ""


def controler(racine):
    racine = Path(racine)
    ecarts = []

    def ecart(code, chemin, message):
        ecarts.append((code, str(Path(chemin).relative_to(racine)) if Path(chemin).is_absolute() else chemin, message))

    notes = {}
    for dossier in ("graphe", "content"):
        for chemin in sorted((racine / dossier).rglob("*.md")):
            if ".obsidian" not in chemin.parts:
                notes[chemin] = lire(chemin)

    # C14 et index des noms (nom du fichier et alias)
    index = {}
    for chemin, (meta, _) in notes.items():
        alias = meta.get("alias") or []
        for nom in [chemin.stem] + (alias if isinstance(alias, list) else [alias]):
            cle = str(nom).casefold()
            if cle in index and index[cle] != chemin:
                ecart("C14", chemin, f"nom ou alias « {nom} » déjà pris par {index[cle].relative_to(racine)}")
            index.setdefault(cle, chemin)

    def note(nom):
        return index.get(str(nom).casefold()) if nom else None

    changelogs = []
    sources = racine / "sources.yaml"
    if sources.exists():
        donnees = yaml.safe_load(sources.read_text(encoding="utf-8")) or {}
        liste = racine / ".claude/hooks/domaines-autorises.txt"
        autorises = {l.strip().lower() for l in liste.read_text().splitlines()
                     if l.strip() and not l.strip().startswith("#")} if liste.exists() else set()
        for s in donnees.get("sources", []):
            url = str(s.get("url", ""))
            if s.get("type") == "changelog":
                changelogs.append(url)
            if (urlparse(url).hostname or "") not in autorises:  # C16
                ecart("C16", sources, f"le domaine de {url} n'est pas dans domaines-autorises.txt")

    evenements = {c: m for c, (m, _) in notes.items() if m.get("type") == "evenement"}

    for chemin, (meta, corps) in notes.items():
        genre = meta.get("type")

        for nom in LIEN.findall(chemin.read_text(encoding="utf-8")):  # C11
            if not note(nom.strip()):
                ecart("C11", chemin, f"lien [[{nom.strip()}]] sans note")

        if meta.get("publication") in PUBLIES:  # C15
            if not jour(meta.get("verifie_le")):
                ecart("C15", chemin, "note publiée sans date verifie_le valide")
            if not section(corps, "Sources"):
                ecart("C15", chemin, "note publiée sans section Sources")

        if genre == "evenement":
            if not jour(meta.get("date_constat")):  # C1
                ecart("C1", chemin, "date_constat absente ou invalide")
            debut, fin = jour(meta.get("fourchette_debut")), jour(meta.get("fourchette_fin"))  # C2
            if not jour(meta.get("date_evenement")) and not (debut and fin and debut < fin):
                ecart("C2", chemin, "ni date_evenement valide, ni fourchette complète et ordonnée")
            preuves = lignes(corps, "prouve_par")  # C3
            urls = [u for p in preuves for u in re.findall(r"https?://[^\s)]+", p)]
            if len(preuves) < 2 and not (len(preuves) == 1 and any(
                    u.startswith(c) for u in urls for c in changelogs)):
                ecart("C3", chemin, f"{len(preuves)} preuve(s) : il en faut deux, ou une d'un changelog")
            type_ev = meta.get("type_evenement")  # C4
            if type_ev not in TYPES_EVENEMENT:
                ecart("C4", chemin, f"type_evenement inconnu : {type_ev}")
            if not note(cible(meta.get("notion"))):
                ecart("C4", chemin, f"notion introuvable : {meta.get('notion')}")
            if type_ev == "notion-absorbee":  # C10
                a, b = cible(meta.get("notion")), cible(meta.get("absorbee_par"))
                if not (a and b and note(a) and note(b) and note(a) != note(b)) or not preuves:
                    ecart("C10", chemin, "absorption sans deux notions distinctes et une preuve")

        elif genre in TYPES_NOTION or "stade" in meta or "etat" in meta:  # C6
            if genre not in TYPES_NOTION:
                ecart("C6", chemin, f"type inconnu : {genre}")
            if genre == "modele":
                if meta.get("etat") not in ETATS | {NON_PRECISE}:
                    ecart("C6", chemin, f"etat invalide : {meta.get('etat')}")
            elif genre in ("offre", "regle", "ligne"):
                if "stade" in meta and meta["stade"] not in STADES | {NON_PRECISE}:
                    ecart("C6", chemin, f"stade invalide : {meta.get('stade')}")
            elif meta.get("stade") not in STADES | {NON_PRECISE}:
                ecart("C6", chemin, f"stade invalide : {meta.get('stade')}")
            nom = str(meta.get("nom") or "").strip()
            if not nom:
                ecart("C6", chemin, "nom vide")
            elif chemin.stem != nom:
                ecart("C6", chemin, f"le fichier devrait s'appeler « {nom}.md »")

            vecus = [note(cible(l)) for l in lignes(corps, "a_vecu")]  # C7
            vecus = [v for v in vecus if v in evenements]
            vecus.sort(key=lambda v: jour(evenements[v].get("date_evenement"))
                       or jour(evenements[v].get("fourchette_fin")) or date.min)
            attendu = None
            for v in vecus:
                resultat = TYPES_EVENEMENT.get(evenements[v].get("type_evenement"))
                if resultat is not None:
                    attendu = resultat
            courant = meta.get("etat" if genre == "modele" else "stade")
            if attendu not in (None, CONSTATE) and attendu != courant:
                ecart("C7", chemin, f"stade « {courant} » au lieu de « {attendu} » (dernier événement)")

            if genre == "fonction":  # C8
                if not any((note(cible(l)) in notes and notes[note(cible(l))][0].get("type") == "produit")
                           for l in lignes(corps, "fait_partie_de")):
                    ecart("C8", chemin, "fonction sans fait_partie_de:: vers un produit")

            if genre == "modele":  # C17
                if not any((note(cible(l)) in notes and notes[note(cible(l))][0].get("type") == "ligne")
                           for l in lignes(corps, "appartient_a")):
                    ecart("C17", chemin, "modèle sans appartient_a:: vers une ligne")

            for l in lignes(corps, "disponible_sur"):  # C9
                n = note(cible(l))
                compte = re.search(r"compte\s*:\s*([^)]+)", l)
                if not n or notes[n][0].get("type") != "surface":
                    ecart("C9", chemin, f"disponible_sur ne vise pas une surface : {l}")
                if not compte or not set(re.split(r"\s*,\s*", compte.group(1).strip())) <= COMPTES:
                    ecart("C9", chemin, f"disponible_sur sans type de compte valide : {l}")

        elif genre == "lecon":  # C12, C13
            if not lignes(corps, "enseigne"):
                ecart("C12", chemin, "aucune ligne enseigne::")
            prerequis = lignes(corps, "prerequis")
            if not prerequis or any(p != "aucun" and not cible(p) for p in prerequis):
                ecart("C12", chemin, "prerequis:: absent, ni lien ni « aucun »")
            if meta.get("niveau") not in NIVEAUX:
                ecart("C12", chemin, f"niveau invalide : {meta.get('niveau')}")
            if not meta.get("offre_minimale"):
                ecart("C12", chemin, "offre_minimale absente")
            if meta.get("perimee") is True and meta.get("publication") in PUBLIES:
                ecart("C13", chemin, "leçon périmée marquée publiable")

    # C12 : les prérequis entre leçons ne forment aucune boucle
    graphe = {c: [note(cible(p)) for p in lignes(corps, "prerequis") if note(cible(p))]
              for c, (m, corps) in notes.items() if m.get("type") == "lecon"}
    etat = {}

    def visiter(c):
        etat[c] = 1
        for s in graphe.get(c, []):
            if etat.get(s) == 1:
                ecart("C12", c, f"boucle de prérequis via {s.stem}")
            elif s in graphe and s not in etat:
                visiter(s)
        etat[c] = 2

    for c in graphe:
        if c not in etat:
            visiter(c)

    # C5 : un événement suivi par Git n'a qu'un commit et aucune modification en cours
    if (racine / "graphe/evenements").is_dir():
        def git(*args):
            r = subprocess.run(["git", "-C", str(racine), *args], capture_output=True, text=True)
            return r.stdout if r.returncode == 0 else ""
        for l in git("status", "--porcelain", "--", "graphe/evenements").splitlines():
            if l[:2].strip() and l[:2] != "??" and "A" not in l[:2]:
                ecart("C5", l[3:].strip().strip('"'), "événement modifié ou supprimé")
        for chemin in evenements:
            rel = chemin.relative_to(racine)
            if rel.parts[:2] == ("graphe", "evenements") and \
                    len(git("log", "--format=%H", "--", str(rel)).split()) > 1:
                ecart("C5", chemin, "événement modifié après son premier commit")

    return ecarts


def main():
    racine = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    ecarts = controler(racine)
    for code, fichier, message in ecarts:
        print(f"{code}\t{fichier}\t{message}")
    print(f"{len(ecarts)} écart(s)." if ecarts else "Aucun écart.")
    return 1 if ecarts else 0


if __name__ == "__main__":
    sys.exit(main())
