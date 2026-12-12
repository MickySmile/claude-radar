#!/usr/bin/env python3
"""Compare l'instantané de la semaine au dernier instantané collecté. Spécification : docs/OUTILS.md."""
import argparse
import difflib
import json
import sys
from pathlib import Path

from collecter import RACINE, chemin_lisible, corps, precedent, semaine_courante


def comparer(semaine, snapshots, diffs):
    dossier = snapshots / semaine
    collecte = json.loads((dossier / "_collecte.json").read_text(encoding="utf-8"))["sources"]
    sortie = diffs / semaine
    sortie.mkdir(parents=True, exist_ok=True)
    rapport = {}
    for ident, info in collecte.items():
        actuel = dossier / f"{ident}.md"
        if info["statut"] != "collectee" or not actuel.exists():
            rapport[ident] = {"compare": False, "raison": info["statut"]}
            continue
        avant = precedent(snapshots, semaine, ident)
        if avant is None:
            rapport[ident] = {"compare": False, "premiere_collecte": True}
            continue
        lignes = list(difflib.unified_diff(
            corps(avant).splitlines(), corps(actuel).splitlines(),
            fromfile=chemin_lisible(avant),
            tofile=chemin_lisible(actuel),
            n=0, lineterm=""))
        (sortie / f"{ident}.diff").write_text("\n".join(lignes) + "\n", encoding="utf-8")
        rapport[ident] = {
            "compare": True,
            "premiere_collecte": False,
            "precedent": avant.parent.name,
            "ajoutees": sum(1 for l in lignes if l.startswith("+") and not l.startswith("+++")),
            "retirees": sum(1 for l in lignes if l.startswith("-") and not l.startswith("---")),
        }
    (sortie / "_diffs.json").write_text(json.dumps({"semaine": semaine, "sources": rapport}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return rapport


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--semaine", default=semaine_courante())
    ap.add_argument("--snapshots", type=Path, default=RACINE / "data" / "snapshots")
    ap.add_argument("--diffs", type=Path, default=RACINE / "data" / "diffs")
    args = ap.parse_args(argv)
    for ident, r in comparer(args.semaine, args.snapshots, args.diffs).items():
        print(f"{ident}: {r}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
