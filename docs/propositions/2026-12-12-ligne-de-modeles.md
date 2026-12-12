# Proposition · type de note pour une ligne de modèles

- **Date** : 2026-12-12 (phase 3 du plan)
- **Constat** : le plan demande des notes pour les lignes de modèles (Claude Fable, Claude Haiku, Claude Mythos, Claude Opus, Claude Sonnet, filtre « Model » du [changelog de Claude](https://claude.com/changelog), instantané `data/snapshots/2026-S50/changelog-claude.md`). Le DDD définit la « Ligne », mais le gabarit `note-notion.md` et la règle C6 ne connaissent que `produit | fonction | surface | modele | offre | regle`. Le DDD réserve « Modèle » à une version précise, avec un état (actif, hérité, déprécié, retiré) : une ligne n'en a pas.
- **Décision prise** : aucune note de ligne n'a été créée. Dans le doute, rien n'est écrit dans le graphe.
- **À trancher par Micky** : ajouter un type `ligne` (sans stade ni état) au gabarit, à C6 et au DDD, avec un lien typé, par exemple `appartient_a:: [[Ligne]]` d'un modèle vers sa ligne ; ou bien créer des notes de modèles (Claude Opus 5.5…) sans notes de ligne.

# Constat associé · offre Education

L'annexe A du DDD cite l'offre Education, mais elle n'apparaît pas dans l'instantané de la page des tarifs du 2026-12-12 (`data/snapshots/2026-S50/offres.md`). Aucune note n'a été créée : sans preuve, pas de fait.
