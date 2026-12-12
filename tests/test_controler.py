import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import controler  # noqa: E402

EV = "graphe/evenements/2026-12-12 Memory constatée.md"
FICHIERS = {
    "sources.yaml": "sources:\n  - id: cl\n    url: https://claude.com/changelog\n    type: changelog\n",
    ".claude/hooks/domaines-autorises.txt": "# commentaire\nclaude.com\n",
    "graphe/produits/Claude.md": "---\ntype: produit\nnom: Claude\nalias: [claude.ai]\nstade: non précisé\npublication: retenu\n---\n# Claude\n",
    "graphe/surfaces/Web.md": "---\ntype: surface\nnom: Web\nstade: disponible\npublication: retenu\n---\n# Web\n",
    "graphe/modeles/Claude Opus 5.5.md": "---\ntype: modele\nnom: Claude Opus 5.5\netat: actif\npublication: retenu\n---\n# Claude Opus 5.5\n"
    "appartient_a:: [[Claude Opus]]\n",
    "graphe/lignes/Claude Opus.md": "---\ntype: ligne\nnom: Claude Opus\npublication: retenu\n---\n# Claude Opus\n",
    "graphe/offres/Pro.md": "---\ntype: offre\nnom: Pro\npublication: retenu\n---\n# Pro\n",
    "graphe/fonctions/Projects.md": "---\ntype: fonction\nnom: Projects\nstade: beta\npublication: retenu\n---\n# Projects\n"
    "fait_partie_de:: [[Claude]]\n",
    "graphe/fonctions/Memory.md": "---\ntype: fonction\nnom: Memory\nstade: disponible\npublication: vert\nverifie_le: 2026-12-12\n---\n"
    "# Memory\n## Liens\nfait_partie_de:: [[Claude]]\ndisponible_sur:: [[Web]] (compte : Individual, Team)\n"
    "## Biographie\na_vecu:: [[2026-12-12 Memory constatée]]\na_vecu:: [[2026-12-13 Memory généralisée]]\n"
    "## Sources\n- [Changelog](https://claude.com/changelog) · lu le 2026-12-12\n",
    EV: "---\ntype: evenement\ntype_evenement: notion-constatee\nnotion: \"[[Memory]]\"\n"
    "date_evenement: 2026-12-12\ndate_constat: 2026-12-12\n---\n# x\n"
    "## Preuves\nprouve_par:: [Changelog](https://claude.com/changelog) · lu le 2026-12-12\n",
    "graphe/evenements/2026-12-13 Memory généralisée.md": "---\ntype: evenement\ntype_evenement: notion-generalisee\n"
    "notion: \"[[Memory]]\"\ndate_evenement:\nfourchette_debut: 2026-12-12\nfourchette_fin: 2026-12-13\ndate_constat: 2026-12-13\n---\n"
    "prouve_par:: [Page](https://exemple.org/a)\nprouve_par:: `data/snapshots/2026-S50/x.md`\n",
    "content/notebook/Bases.md": "---\ntype: lecon\nniveau: decouverte\noffre_minimale: Free\nperimee: false\npublication: retenu\n---\n"
    "enseigne:: [[Memory]]\nprerequis:: aucun\n",
    "content/notebook/Suite.md": "---\ntype: lecon\nniveau: pratique\noffre_minimale: Pro\nperimee: false\npublication: retenu\n---\n"
    "enseigne:: [[Memory]]\nprerequis:: [[Bases]]\n",
}

ABSORPTION = ("graphe/evenements/2026-12-14 Projects absorbée.md",
              "---\ntype: evenement\ntype_evenement: notion-absorbee\nnotion: \"[[Projects]]\"\nabsorbee_par: \"[[{par}]]\"\n"
              "date_evenement: 2026-12-14\ndate_constat: 2026-12-14\n---\nprouve_par:: [Changelog](https://claude.com/changelog/x)\n")


def remplacer(chemin, avant, apres):
    return lambda r: (r / chemin).write_text((r / chemin).read_text().replace(avant, apres))


def ecrire(chemin, texte):
    return lambda r: ((r / chemin).parent.mkdir(parents=True, exist_ok=True), (r / chemin).write_text(texte))


def commit(r):
    subprocess.run(["git", "-C", str(r), "commit", "-qam", "modif"], check=True)


# Pour chaque règle : (cas vert ajouté au témoin, ou None si le témoin suffit ; cas rouge)
CAS = {
    "C1": (None, remplacer(EV, "date_constat: 2026-12-12", "date_constat: 2026-13-45")),
    "C2": (None, remplacer("graphe/evenements/2026-12-13 Memory généralisée.md", "fourchette_fin: 2026-12-13", "fourchette_fin: 2026-12-01")),
    "C3": (None, remplacer("graphe/evenements/2026-12-13 Memory généralisée.md", "prouve_par:: `data", "voir `data")),
    "C4": (None, remplacer(EV, "notion-constatee", "notion-inventee")),
    "C5": (None, lambda r: (remplacer(EV, "# x", "# y")(r), commit(r))),
    "C6": (None, remplacer("graphe/surfaces/Web.md", "stade: disponible", "stade: statut")),
    "C7": (None, remplacer("graphe/fonctions/Memory.md", "stade: disponible", "stade: beta")),
    "C8": (None, remplacer("graphe/fonctions/Projects.md", "fait_partie_de:: [[Claude]]", "fait_partie_de:: [[Web]]")),
    "C9": (None, remplacer("graphe/fonctions/Memory.md", "(compte : Individual, Team)", "")),
    "C10": (ecrire(ABSORPTION[0], ABSORPTION[1].format(par="Memory")), ecrire(ABSORPTION[0], ABSORPTION[1].format(par="Projects"))),
    "C11": (None, remplacer("graphe/offres/Pro.md", "# Pro", "# Pro\nvoir [[Inexistant]]")),
    "C12": (None, remplacer("content/notebook/Bases.md", "prerequis:: aucun", "prerequis:: [[Suite]]")),
    "C13": (None, remplacer("content/notebook/Bases.md", "perimee: false\npublication: retenu", "perimee: true\npublication: vert")),
    "C14": (None, remplacer("graphe/offres/Pro.md", "nom: Pro", "nom: Pro\nalias: [CLAUDE.AI]")),
    "C15": (None, remplacer("graphe/fonctions/Memory.md", "verifie_le: 2026-12-12", "verifie_le: AAAA-MM-JJ")),
    "C17": (None, remplacer("graphe/modeles/Claude Opus 5.5.md", "[[Claude Opus]]", "[[Claude]]")),
    "C16": (None, remplacer("sources.yaml", "https://claude.com/changelog", "https://exemple.org/changelog")),
}


class TestControler(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.r = Path(self.tmp.name)
        for chemin, texte in FICHIERS.items():
            ecrire(chemin, texte)(self.r)
        for args in (["init", "-q"], ["config", "user.email", "t@t"], ["config", "user.name", "t"],
                     ["add", "-A"], ["commit", "-qm", "témoin"]):
            subprocess.run(["git", "-C", str(self.r), *args], check=True)

    def tearDown(self):
        self.tmp.cleanup()

    def codes(self):
        return {e[0] for e in controler.controler(self.r)}

    def test_temoin_sans_ecart(self):
        self.assertEqual(controler.controler(self.r), [])

    def test_dix_sept_regles(self):
        self.assertEqual(len(CAS), 17)
        for code, (vert, rouge) in CAS.items():
            with self.subTest(code=code):
                self.setUp()
                if vert:
                    vert(self.r)
                self.assertNotIn(code, self.codes(), "cas vert")
                rouge(self.r)
                self.assertIn(code, self.codes(), "cas rouge")
                self.tearDown()

    def test_nouvel_evenement_non_commite_accepte(self):
        ecrire("graphe/evenements/2026-12-15 Pro constatée.md",
               FICHIERS[EV].replace("[[Memory]]", "[[Pro]]"))(self.r)
        self.assertEqual(controler.controler(self.r), [])


if __name__ == "__main__":
    unittest.main()
