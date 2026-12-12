# Journal de veille

Une ligne par étape terminée. Une semaine est close quand sa dernière ligne dit « semaine close ».

| Date | Semaine | Playbook | Étape | Résultat |
| --- | --- | --- | --- | --- |
| 2026-12-12 | 2026-S50 | PB0 | 1 · Ouvrir la semaine | Semaine ouverte ; aucune semaine précédente à clore ; dossier `data/snapshots/2026-S50/` présent depuis la phase 2. Travail sur `claude/friendly-meitner-depxej` (branche imposée par la session), pas sur `claude/veille-2026-S50` |
| 2026-12-12 | 2026-S50 | PB0 | 2 · Collecter | Collecte déjà faite le 2026-12-12 à 14 h 37 UTC (phase 2) : huit sources « collectee ». Script non relancé : il réécrirait `_collecte.json`, et un instantané ne se réécrit pas |
| 2026-12-12 | 2026-S50 | PB0 | 3 · Comparer | `_diffs.json` : `premiere_collecte` pour les huit sources, aucune différence à juger |
| 2026-12-12 | 2026-S50 | PB0 | 4-5 · Signaux | Vigie : 42 signaux dans `data/signaux/2026-S50.md` (26 `changelog-claude`, 16 `notes-platform`, entrées du 7 au 11 décembre) ; étape 5 sans objet (première collecte) ; aucune consigne piégée. `changelog-claude-code` non dépouillé : cinq versions et environ 1 100 lignes de corrections dans la semaine, au-delà du plafond de 30 signaux ; règle de dépouillement à fixer par Micky |
| 2026-12-12 | 2026-S50 | PB0 | 6 · Doublons | 42 signaux → 32 changements (`data/changements.json`) : S05+S28, S07+S32, S08+S30, S09+S31, S11+S33, S12+S37, S13+S34, S16+S39+S42, S17+S40. Fait à la main, faute de script ; aucune semaine passée à écarter |
| 2026-12-12 | 2026-S50 | PB0 | 7 · Confirmer | 32 changements confirmés : chacun vient d'une source de type `changelog` (annonce datée). Étape 8 sans objet |
