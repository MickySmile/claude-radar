import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import lot  # noqa: E402

FICHIERS = {
    "graphe/produits/Claude.md": "---\ntype: produit\nnom: Claude\npublication: retenu\n---\n# Claude\nTexte retenu.\n",
    "graphe/fonctions/Memory.md": "---\ntype: fonction\nnom: Memory\npublication: vert\nverifie_le: 2026-12-12\n---\n"
    "# Memory\nfait_partie_de:: [[Claude]]\na_vecu:: [[2026-12-12 Memory constatée]]\n",
    "graphe/fonctions/Projects.md": "---\ntype: fonction\nnom: Projects\npublication: retenu\n---\n# Projects\n",
    "graphe/evenements/2026-12-12 Memory constatée.md": "---\ntype: evenement\nnotion: \"[[Memory]]\"\n"
    "date_constat: 2026-12-12\n---\n# x\nprouve_par:: `data/snapshots/2026-S50/cl.md`\nprouve_par:: [Changelog](https://claude.com/changelog)\n",
    "graphe/evenements/2026-12-12 Projects constatée.md": "---\ntype: evenement\nnotion: \"[[Projects]]\"\n---\n# y\n",
    "content/notebook/lecon-memory.md": "---\ntype: lecon\npublication: vert\n---\n# Leçon\nenseigne:: [[Memory]]\n",
    "content/notebook/lecon-projects.md": "---\ntype: lecon\npublication: vert\n---\n# Leçon\nenseigne:: [[Projects]]\n",
    "content/notebook/suite.md": "---\ntype: lecon\npublication: vert\n---\n# Suite\nprerequis:: [[lecon-projects]]\n",
    "content/veille/2026-S50.md": "---\ntype: bilan\npublication: valide\n---\n# Bilan\n"
    "- Memory · [[2026-12-12 Memory constatée]]\n- Projects · [[2026-12-12 Projects constatée]]\n",
}


class Lot(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.racine = Path(self.tmp.name)
        for chemin, texte in FICHIERS.items():
            (self.racine / chemin).parent.mkdir(parents=True, exist_ok=True)
            (self.racine / chemin).write_text(texte, encoding="utf-8")
        self.sortie = self.racine / "site/docs"
        self.code = lot.main(self.racine, self.sortie)

    def tearDown(self):
        self.tmp.cleanup()

    def page(self, rel):
        return (self.sortie / rel).read_text(encoding="utf-8")

    def test_tri(self):
        self.assertEqual(self.code, 0)
        pages = {p.relative_to(self.sortie).as_posix() for p in self.sortie.rglob("*.md")}
        self.assertEqual(pages, {
            "index.md", "fonctions/Memory.md", "evenements/2026-12-12 Memory constatée.md",
            "notebook/lecon-memory.md", "veille/2026-S50.md"})  # retenus : par verdict, dépendance, cascade

    def test_lien_vers_retenu_devient_texte(self):
        texte = self.page("fonctions/Memory.md")
        self.assertIn("fait_partie_de:: Claude\n", texte)
        self.assertIn("(../evenements/2026-12-12%20Memory%20constat%C3%A9e.md)", texte)
        self.assertIn("Dernière vérification : 2026-12-12", texte)

    def test_rien_de_data(self):
        texte = self.page("evenements/2026-12-12 Memory constatée.md")
        self.assertNotIn("data/", texte)
        self.assertIn("claude.com/changelog", texte)

    def test_lettre_filtree(self):
        texte = self.page("veille/2026-S50.md")
        self.assertIn("- Memory", texte)
        self.assertNotIn("Projects", texte)

    def test_verifier_rouge(self):
        (self.sortie / "produits").mkdir()
        (self.sortie / "produits/Claude.md").write_text("data/snapshots/x", encoding="utf-8")
        publies = lot.trier(lot.charger(self.racine), lot.index_noms(lot.charger(self.racine)))
        self.assertEqual(len(lot.verifier(self.sortie, publies)), 2)


if __name__ == "__main__":
    unittest.main()
