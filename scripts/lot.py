#!/usr/bin/env python3
"""Trie le lot et écrit les pages du site (PB6, étapes 4, 6, 8 et 9), selon docs/OUTILS.md.

Usage : python3 scripts/lot.py [racine] [sortie]   (par défaut : . et site/docs)
Écrit une page par note publiable ; affiche les retenus ; sort avec 1 si la vérification échoue.
"""
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

from controler import PUBLIES, lire

DEPENDANTS = {"lecon", "cannibalisation"}  # retenus s'ils citent une note retenue
LIEN = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|([^\]]*))?\]\]")
INTERNE = "data/"  # instantanés et différences : jamais publiés


def charger(racine):
    notes = {}
    for dossier in ("graphe", "content"):
        for p in sorted((racine / dossier).rglob("*.md")):
            if ".obsidian" not in p.parts:
                notes[p.relative_to(racine)] = lire(p)
    return notes


def index_noms(notes):
    noms = {}
    for p, (meta, _) in notes.items():
        noms[p.stem.lower()] = p
        for a in meta.get("alias") or []:
            noms[str(a).lower()] = p
    return noms


def cibles(texte, noms):
    return {noms.get(m.group(1).strip().lower()) for m in LIEN.finditer(texte)} - {None}


def trier(notes, noms):
    """Rend l'ensemble des notes à publier (PB6 étape 4)."""
    publies = {p for p, (m, _) in notes.items() if m.get("publication") in PUBLIES}
    change = True
    while change:  # une leçon qui cite une leçon retenue est retenue à son tour
        change = False
        for p in list(publies):
            meta, corps = notes[p]
            if meta.get("type") in DEPENDANTS and not cibles(corps, noms) <= publies:
                publies.discard(p)
                change = True
    # Un événement suit la notion qu'il concerne ; il n'a pas de verdict propre.
    for p, (meta, _) in notes.items():
        if meta.get("type") == "evenement" and cibles(str(meta.get("notion", "")), noms) & publies:
            publies.add(p)
    # Le bilan devient la lettre : il entre s'il est publiable, filtré ligne à ligne dans rendre().
    return publies


def destination(p):
    return Path(*p.parts[1:])  # graphe/fonctions/X.md -> fonctions/X.md


def rendre(p, notes, noms, publies):
    meta, corps = notes[p]
    ici = destination(p).parent

    def lien(m):
        nom = m.group(2) or m.group(1).strip()
        cible = noms.get(m.group(1).strip().lower())
        if cible not in publies:
            return nom  # note retenue : le nom seul, sans lien (décision de Micky, 13 décembre 2026)
        rel = Path(*[".."] * len(ici.parts), destination(cible))
        return f"[{nom}]({quote(rel.as_posix())})"

    lignes = []
    for l in corps.splitlines():
        if INTERNE in l:
            continue
        if meta.get("type") == "bilan" and l.startswith("- ") and not cibles(l, noms) <= publies:
            continue  # lettre : seules les lignes des contenus à publier (PB6 étape 6)
        lignes.append(LIEN.sub(lien, l))
    date = meta.get("verifie_le") or meta.get("date_constat") or "non précisé"
    return "\n".join(lignes).rstrip() + f"\n\n---\n*Dernière vérification : {date}.*\n"


def verifier(sortie, publies):
    """PB6 étape 9 : rien de data/, aucune note retenue."""
    attendues = {destination(p) for p in publies}
    ecarts = []
    for f in sortie.rglob("*.md"):
        rel = f.relative_to(sortie)
        if rel != Path("index.md") and rel not in attendues:
            ecarts.append(f"page sans verdict vert ou validé : {rel}")
        if INTERNE in f.read_text(encoding="utf-8"):
            ecarts.append(f"chemin interne {INTERNE} : {rel}")
    return ecarts


def main(racine=".", sortie="site/docs"):
    racine, sortie = Path(racine), Path(sortie)
    notes = charger(racine)
    noms = index_noms(notes)
    publies = trier(notes, noms)
    if sortie.exists():
        shutil.rmtree(sortie)
    for p in sorted(publies):
        f = sortie / destination(p)
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(rendre(p, notes, noms, publies), encoding="utf-8")
    pages = sorted(destination(p) for p in publies)
    accueil = ["# Claude Radar", "", "Les évolutions de la plateforme Claude, datées et prouvées.", ""]
    accueil += [f"- [{d.stem}]({quote(d.as_posix())})" for d in pages if d.parts[0] != "evenements"]
    (sortie / "index.md").write_text("\n".join(accueil) + "\n", encoding="utf-8")
    for p in sorted(set(notes) - publies):
        print(f"retenu : {p}")
    print(f"{len(publies)} pages publiées, {len(notes) - len(publies)} notes retenues")
    ecarts = verifier(sortie, publies)
    for e in ecarts:
        print(f"ÉCART : {e}")
    return 1 if ecarts else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
