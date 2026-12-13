# Outils du dépôt — scripts et contrôles bloquants

Ce fichier est la spécification des scripts de `scripts/`. Ils font les étapes de type OUTIL des playbooks. Python 3, bibliothèque standard et PyYAML. Chaque script a ses tests dans `tests/` : au moins un cas qui passe et un cas qui échoue par règle.

## scripts/collecter.py

- **Entrée** : `sources.yaml` ; option `--semaine AAAA-Sxx` (par défaut la semaine ISO en cours, heure de Paris).
- **Pages suivantes** : si une source porte `pages: N` dans `sources.yaml`, le script lit aussi `<adresse>?page=2` à `?page=N` et les met bout à bout dans le même instantané. Sans cette clé, une seule page.
- **Fait** : lit chaque adresse, trois essais espacés de dix secondes, délai de trente secondes. Écrit `data/snapshots/AAAA-Sxx/<id>.md` : un en-tête (adresse, date et heure UTC, code HTTP, `methode: script`, empreinte SHA-256), puis le texte de la page sans scripts ni styles.
- **Statuts**, écrits dans `data/snapshots/AAAA-Sxx/_collecte.json` :
  - `collectee` ;
  - `injoignable` : aucun instantané écrit ;
  - `deplacee` : redirection vers un autre domaine ; la nouvelle adresse est notée, elle n'est pas suivie ;
  - `tronquee` : texte inférieur à la moitié de l'instantané précédent ; aucun instantané écrit.
- **Jamais** : réécrire un instantané existant ; lire une adresse absente de `sources.yaml`.

## scripts/comparer.py

- **Entrée** : la semaine en cours et le dernier instantané `collectee` de chaque source.
- **Fait** : écrit `data/diffs/AAAA-Sxx/<id>.diff` (différences ligne à ligne) et `_diffs.json` (lignes ajoutées et retirées par source, `premiere_collecte: true` s'il n'y a pas de précédent).
- **Jamais** : comparer si l'un des deux instantanés manque. Une source `injoignable` ou `tronquee` ne produit aucune différence.

## scripts/controler.py

Parcourt `graphe/` et `content/`. Affiche une ligne par écart (code, fichier, message) et sort avec le code 1 s'il y en a un.

| Code | Règle |
| --- | --- |
| C1 | Un événement a une `date_constat` valide. |
| C2 | Un événement a une `date_evenement` valide, ou une fourchette complète dont le début précède la fin. |
| C3 | Un événement a deux lignes `prouve_par::`, ou une seule si son adresse commence par celle d'une source de type `changelog`. |
| C4 | Le `type_evenement` est dans la liste ci-dessous ; `notion` pointe vers une note existante. |
| C5 | Aucun fichier de `graphe/evenements/` n'a été modifié après son premier commit. |
| C6 | Une note de notion a un `type` et un `stade` (ou un `etat`) dans les listes du gabarit, un `nom` non vide, et son fichier porte ce nom. « non précisé » est accepté comme stade ou état ; une offre, une règle ou une ligne peut n'avoir aucun stade. |
| C7 | Le stade d'une notion est celui que donne le dernier événement de sa biographie. |
| C8 | Une fonction a au moins une ligne `fait_partie_de::` vers une note de type produit. |
| C9 | Chaque ligne `disponible_sur::` pointe vers une note de type surface et indique un type de compte. |
| C10 | Un événement `notion-absorbee` cite deux notions distinctes (`notion` et `absorbee_par`) et au moins une preuve. |
| C11 | Tout lien `[[…]]` pointe vers une note existante, par son nom ou un alias. |
| C12 | Une leçon a au moins une ligne `enseigne::`, une ligne `prerequis::` (un lien ou « aucun »), un `niveau` et une `offre_minimale`. Les prérequis ne forment aucune boucle. |
| C13 | Une leçon `perimee: true` n'est ni `vert` ni `valide`. |
| C14 | Deux notes n'ont jamais le même nom ou alias, sans tenir compte de la casse. |
| C15 | Une note `vert` ou `valide` a une date `verifie_le` et une section Sources non vide. |
| C16 | Le domaine de chaque adresse de `sources.yaml` figure dans `.claude/hooks/domaines-autorises.txt`. |
| C17 | Un modèle a au moins une ligne `appartient_a::` vers une note de type ligne. |

## Types d'événement et stade qui en résulte

| Type | Stade ou état résultant |
| --- | --- |
| `notion-constatee` | celui constaté à la première observation |
| `notion-annoncee` | annoncee |
| `notion-ouverte-en-apercu` | apercu-de-recherche |
| `notion-passee-en-beta` | beta |
| `notion-generalisee` | disponible |
| `disponibilite-etendue`, `notion-modifiee`, `notion-renommee` | inchangé |
| `notion-depreciee` | depreciee |
| `notion-absorbee` | inchangé (l'absorption accompagne une dépréciation ou un retrait) |
| `notion-retiree` | retiree |
| `notion-retablie` | celui indiqué par la preuve |
| `modele-lance` | actif |
| `modele-herite` | herite |
| `modele-deprecie` | deprecie |
| `modele-retire` | retire |
| `acces-suspendu`, `acces-retabli` | inchangé |
| `offre-creee`, `offre-modifiee`, `offre-supprimee`, `limite-modifiee`, `tarif-modifie`, `regle-mise-a-jour` | sans stade |
| `evenement-corrige`, `evenement-annule` | recalculé sans l'événement visé |

Un événement correctif (`evenement-corrige`) nomme l'événement visé dans la propriété `corrige` (lien `[[…]]`) et dit dans son corps ce qui change. L'événement visé reste tel quel.

## Règles d'arbitrage des signaux (décisions de Micky, 12 décembre 2026)

Elles s'appliquent à l'étape 9 de PB0, avant de classer un signal incertain.

| # | Cas | Règle |
| --- | --- | --- |
| A1 | Nom de la notion | Le nom officiel est celui du titre de l'entrée du changelog. Les autres noms vus dans les preuves deviennent des alias. |
| A2 | Deux sources diffèrent selon le produit | Les deux sont vraies : une disponibilité par produit, chacune avec sa preuve. |
| A3 | Stade non écrit dans la preuve | Stade « non précisé », jamais deviné. |
| A4 | Date floue (un mois, une saison) | Une fourchette : premier et dernier jour de la période citée. |
| A5 | Hors périmètre (page de statut, par exemple) | Le signal est ignoré, et noté comme tel au journal. |
| A6 | Notion absente du graphe | Créer sa note et sa fiche, au stade que donne l'événement, sinon « non précisé », avec `publication: retenu`. |
| A7 | Cowork | Ses fonctions font partie du produit Claude. Les étiquettes officielles sont gardées telles quelles (Dispatch reste « Deprecated »). |
| A8 | Étiquette de stade publiée (décision du 13 décembre 2026) | Elle l'emporte sur A3 et A6 : une notion nouvelle prend le stade de son étiquette officielle (IP Allowlist API : « Beta »). « Non précisé » seulement sans étiquette ni stade écrit. |
| A9 | Rattachement par la page des notes de Claude Platform | Une fonction prouvée par la seule page `notes-platform`, sans autre produit nommé, fait partie de Claude Platform : la page déclare lister les changements de la Claude API, des SDK et de la Claude Console. |
| A10 | Nom tiré d'un titre | Le nom est la partie du titre qui nomme la chose, sans le verbe ni la phrase autour (« Auto mode for custom tools », « connector requests ») ; sans titre (notes de Claude Platform), le texte du lien qui la nomme (« pause an agent »). |
| A11 | Deux noms pour une même offre de plugin | Une seule notion, au nom de l'entrée qui annonce sa disponibilité (Intuit QuickBooks) ; l'autre nom (QuickBooks Financial Platform) n'a pas de note. |
| A12 | Absorption décidée par Micky, sans annonce d'Anthropic | Une fiche de cannibalisation `publication: retenu`, sans événement `notion-absorbee` (cas de Cowork → Claude). |

## Dépouillement du changelog de Claude Code

Décision de Micky du 13 décembre 2026 (elle remplace les règles précédentes) :

- Les signaux de Claude Code viennent du changelog complet (`changelog-claude-code`).
- Seules comptent les lignes qui annoncent un ajout, un retrait ou une dépréciation. Les corrections de bugs et les « improvements » sont ignorés.
- Un signal par version : il regroupe les lignes retenues de cette version, avec le numéro de version et sa date.
- « What's new » (`digest-claude-code`) reste une source secondaire : quand elle reprend, elle sert de preuve, jamais de source de signaux. Le 12 décembre 2026, elle s'arrêtait à la semaine 37 (septembre 2026).

## Correspondance avec les noms cités dans les playbooks

Les playbooks nomment des savoir-faire. Voici ce qui les réalise dans ce dépôt.

| Nom dans un playbook | Réalisé par |
| --- | --- |
| `collecter-sources`, `instantaner-page` | `scripts/collecter.py` ; le sous-agent `vigie` en secours |
| `diff-semaine` | `scripts/comparer.py` |
| `normaliser-signal` | le sous-agent `vigie`, à partir des fichiers de différences |
| `verifier-dater`, `detecter-cannibalisation` | le sous-agent `analyste` |
| `classer-changement`, `tenir-graphe` | le sous-agent `comparateur`, puis `scripts/controler.py` |
| `rediger-fiche`, `ecrire-lecon` | le sous-agent `pedagogue` |
| `chainer-parcours` | la règle C12 de `scripts/controler.py` |
| `veille-hebdo`, `router-playbook` | la skill `veille-hebdo` |
| `auditer-faits`, `controler-lecon` | le sous-agent `redacteur-en-chef` |
| `decider-publication`, `lettre-semaine`, `construire-site`, `publier` | `scripts/lot.py` et le sous-agent `publieur` |

Deux précisions sur PB6. La file d'attente est la description de la pull request. La validation de Micky est la fusion de cette pull request ; la construction du site et sa mise en ligne se font à la fusion.

## scripts/lot.py

Réalise `decider-publication`, `lettre-semaine` et la partie OUTIL de `construire-site` (PB6, étapes 4, 6, 8 et 9). Spécifié le 13 décembre 2026 (phase 5).

- **Entrée** : `graphe/` et `content/` ; arguments facultatifs `[racine] [sortie]` (par défaut `.` et `site/docs`).
- **Tri** (étape 4) : une note est publiée si `publication` vaut `vert` ou `valide`. Une leçon ou une cannibalisation qui cite une note non publiée est retenue, en cascade. Un événement est publié si la notion qu'il concerne l'est ; il n'a pas de verdict propre.
- **Liens** (décision de Micky du 13 décembre 2026) : un lien `[[…]]` vers une note publiée devient un lien vers sa page ; un lien vers une note retenue devient le nom seul, sans lien ni contenu.
- **Lettre** (étape 6) : le bilan de la semaine, s'il est publiable, devient la lettre ; seules restent ses lignes dont tous les liens visent des notes publiées. Aucun texte nouveau.
- **Pages** (étape 8) : une page par note publiée, sans en-tête YAML, dans `site/docs/` (vidé à chaque passage) ; à la fin, « Dernière vérification » avec `verifie_le`, sinon `date_constat`. Toute ligne qui contient `data/` est retirée. Une page d'accueil liste les fiches, règles, leçons et lettres.
- **Vérification** (étape 9) : aucune page sans verdict vert ou validé ; aucune page qui contient `data/`. Sort avec 1 sinon.
- **Construction et mise en ligne** : MkDocs Material (`site/mkdocs.yml`, sortie `site/public/`, ni l'un ni l'autre versionnés) ; à chaque envoi sur `main`, `.github/workflows/site.yml` lance `controler.py`, `lot.py`, `mkdocs build --strict`, vérifie qu'aucun `data/snapshots` n'apparaît, puis déploie sur GitHub Pages. Aucun secret : le déploiement utilise le jeton fourni par GitHub Actions.
