# DDD — Plateforme Claude (Claude Radar)

> Suivre, dater et expliquer l'évolution de la plateforme Claude, pour des professionnels qui veulent rester à jour et apprendre.

**Version** : v0.1 · 10 décembre 2026 · à déposer dans le dépôt sous `domaine/DDD.md`
**Présentation du projet** : https://claude.ai/artifact/9REaHhmHUDBjPKUwSmjv62

## Cadrage

- **Périmètre** : la plateforme Claude telle qu'Anthropic la publie (produits, fonctions, surfaces, modèles, offres, règles), et l'activité du Radar qui l'observe, la met en perspective et l'enseigne. Hors périmètre : le fonctionnement interne des modèles, les produits d'autres éditeurs, le code du site.
- **Acteurs** :
  - **Anthropic** : émet les changements ; ne connaît pas le Radar.
  - **Les agents du Radar** : Chef de veille, Vigie, Comparateur, Analyste, Pédagogue, Rédacteur en chef, Publieur.
  - **Micky** : arbitre les signaux incertains, valide ce que l'audit retient, lance le rattrapage.
  - **Le lecteur** : professionnel qui suit Claude ou qui l'apprend.
- **Sources** : la conversation de conception du 10 décembre 2026 ; les pages officielles consultées le même jour (annexe C).
- **Mode** : express. Les hypothèses sont marquées `[H]`, les questions sont regroupées en fin de document.

**Deux zones.** Quatre contextes décrivent la plateforme (Catalogue, Modèles, Accès et offres, Gouvernance) : ils tiennent l'état de chaque notion. Trois contextes décrivent le travail du Radar (Veille, Apprentissage, Édition). La Veille est la seule porte d'entrée : tout ce qui vient d'Anthropic y est traduit en événements datés avant d'atteindre les autres contextes.

## Sous-domaines

| Sous-domaine | Importance | Rôle économique | Posture IA |
| --- | --- | --- | --- |
| Suivi du catalogue | support | crée de l'engagement | assister |
| Suivi des modèles | support | crée de l'engagement | assister |
| Suivi des accès et offres | support | crée de l'engagement | assister |
| Suivi de la gouvernance | support | assure la conformité | assister |
| Détection des changements | générique | crée de l'engagement | automatiser |
| Mise en perspective | cœur | crée de l'engagement | augmenter l'humain |
| Apprentissage | cœur | génère du revenu `[H]` | augmenter l'humain |
| Édition | support | assure la conformité | assister |

## Chronologie des événements

**A. Ce que fait Anthropic** (constaté par la Veille)

1. Anthropic → Annoncer une fonction ou un produit → **Notion annoncée** → règle : quand une notion est annoncée, alors créer sa fiche au stade « annoncée ».
2. Anthropic → Ouvrir à un public restreint → **Notion ouverte en aperçu de recherche** ou **Notion passée en bêta** → règle : quand le stade change, alors mettre à jour la disponibilité (surfaces, types de compte).
3. Anthropic → Généraliser → **Notion généralisée** → règle : quand une notion est généralisée, alors proposer une leçon de niveau découverte.
4. Anthropic → Étendre → **Disponibilité étendue** (nouvelle surface, nouvelle offre, nouvelle région) → règle : quand la disponibilité change, alors mettre à jour la comparaison concernée.
5. Anthropic → Modifier → **Notion modifiée** (limite, comportement, réglage par défaut) → règle : quand une notion est modifiée, alors consigner l'avant et l'après.
6. Anthropic → Renommer → **Notion renommée** → règle : quand une notion est renommée, alors garder la même fiche et passer l'ancien nom en alias.
7. Anthropic → Déprécier → **Notion dépréciée** → règle : quand une notion est dépréciée, alors chercher son remplaçant ; s'il existe, enregistrer **Notion absorbée**.
8. Anthropic → Retirer → **Notion retirée** → règle : quand une notion est retirée, alors réviser les leçons liées et proposer une leçon d'histoire.
9. Anthropic → Rétablir → **Notion rétablie** (cas limite) → règle : quand une notion est rétablie, alors créer un nouvel événement ; le retrait reste dans la biographie.
10. Anthropic → Lancer un modèle → **Modèle lancé** → règle : quand un modèle est lancé, alors créer sa fiche technique et mettre à jour la comparaison des modèles.
11. Anthropic → Changer l'état d'un modèle → **Modèle passé en hérité**, **Modèle déprécié**, **Modèle retiré** → règle : quand un modèle est déprécié, alors afficher sa date de retrait et son remplaçant sur toutes les pages qui le citent.
12. Anthropic ou une autorité → Restreindre l'accès → **Accès suspendu**, puis **Accès rétabli** → règle : quand un accès est suspendu ou rétabli, alors dater les deux événements et renvoyer au texte officiel, sans commentaire.
13. Anthropic → Changer une offre → **Offre créée**, **Offre modifiée**, **Offre supprimée**, **Limite modifiée**, **Tarif modifié** → règle : quand une valeur change, alors consigner l'ancienne et la nouvelle.
14. Anthropic → Changer une règle → **Règle mise à jour** → règle : quand une règle est mise à jour, alors noter sa date d'effet et sa portée.

**B. Ce que fait le Radar**

15. Tâche planifiée → Lancer la veille → **Semaine ouverte**.
16. Vigie → Collecter les sources → **Source collectée**, ou **Source injoignable**, ou **Source déplacée** → règle : quand une source est injoignable, alors réessayer puis noter le trou au journal, sans rien en conclure ; quand une source est déplacée, alors corriger `sources.yaml` et garder l'ancienne adresse.
17. Comparateur → Comparer à la semaine précédente → **Signal repéré**.
18. Comparateur → Confirmer → **Changement confirmé**, ou **Signal classé incertain** → règle : quand un signal est incertain, alors l'envoyer à l'arbitrage de Micky.
19. Comparateur → Qualifier → **Événement qualifié** → règle : quand un événement est qualifié, alors lancer le playbook de son type.
20. Analyste → Mettre en perspective → **Cannibalisation établie**, **Comparaison mise à jour**, **Terme inconnu signalé** → règle : quand un terme inconnu est signalé, alors proposer une révision de ce DDD.
21. Pédagogue → Rédiger ou réviser → **Fiche créée**, **Fiche révisée**, **Leçon rédigée**, **Leçon révisée**, **Leçon marquée périmée**, **Parcours rechaîné**.
22. Rédacteur en chef → Auditer le lot → **Lot audité vert**, ou **Contenu retenu** → règle : quand un contenu est retenu, alors il attend Micky et le reste du lot continue `[H]`.
23. Micky → Arbitrer → **Contenu validé**, **Événement corrigé**, **Événement annulé**, **Signal écarté**.
24. Publieur → Publier → **Semaine publiée**.
25. Micky → Lancer le rattrapage d'une année → **Année reconstituée** → règle : quand une année est reconstituée, alors la contrôler avant de lancer la suivante.

**Points chauds**

- **« Claude »** a trois sens : la marque, le produit (l'application) et les modèles. Chaque fiche doit dire duquel elle parle.
- **« Déprécié »** a deux sens : un stade de lancement pour une fonction, et un état contractuel pour un modèle (avec date de retrait et remplaçant). C'est la frontière entre Catalogue et Modèles.
- **Produit ou surface ?** Claude Code est un produit ; le terminal (CLI), l'IDE, le Desktop et le Web sont ses surfaces. Les deux mots étaient confondus dans la première esquisse.
- **« Projet »**, **« mémoire »**, **« plugin »**, **« agent »** désignent des choses différentes selon le produit (application Claude, Claude Code, API). Une fiche par sens, reliées entre elles.
- **Cowork** : le nom apparaît encore dans le changelog (entrée du 8 décembre 2026) et dans la navigation du site, mais plus dans le tableau des offres. Statut à instruire par la Veille, sans conclure.
- **« Unified Claude »** : terme vu dans une entrée du changelog du 9 décembre 2026, sens à vérifier.
- **Claude Academy et Anthropic Academy** : deux noms et deux adresses coexistent ; la relation entre les deux n'est pas établie.
- **« Notion »** désigne ici un concept du domaine, jamais l'application du même nom.

## Contextes délimités

### Contexte : Catalogue

- **Finalité** : décrire ce que la plateforme Claude permet de faire, et où : ses produits, leurs fonctions et les surfaces où on les utilise. C'est la carte de référence que tous les autres contextes citent. Les noms sont ceux d'Anthropic, jamais traduits ni réinventés.
- **Sous-domaine** : Suivi du catalogue — support — posture IA : assister
- **Rôle** : tient un référentiel ; donne l'état d'une notion à une date en rejouant ses événements.
- **Langage** :

  | Terme | Définition dans ce contexte |
  | --- | --- |
  | Notion | Tout ce qui a une fiche : produit, fonction, surface, modèle, offre, règle. Terme commun à tous les contextes. |
  | Produit | Ensemble distribué sous un nom par Anthropic (étiquette « Product » du changelog). Exemples : Claude, Claude Code. |
  | Fonction | Ce qu'un utilisateur peut faire dans un produit (étiquette « Feature »). Exemples : Projets, Mémoire, Artefacts. Synonymes écartés : fonctionnalité, capacité. |
  | Surface | L'endroit où l'on utilise un produit (étiquette « Surface ») : Web, Desktop, Mobile, CLI, IDE, Slack… Un produit n'est pas une surface. |
  | Disponibilité | Le fait qu'une fonction soit utilisable sur une surface, pour un type de compte, à un stade donné. |
  | Stade | Position d'un produit ou d'une fonction dans son cycle de vie : annoncée, aperçu de recherche, bêta, disponible, dépréciée, retirée. Synonyme écarté : statut. |
  | Annoncée | Présentée publiquement, pas encore utilisable. |
  | Aperçu de recherche | (research preview) Ouverte à un public restreint pour apprendre de l'usage ; peut changer ou disparaître. |
  | Bêta | Utilisable mais non stabilisée ; parfois à activer. |
  | Disponible | (generally available) Ouverte à tous les comptes visés et stabilisée. |
  | Dépréciée | Encore utilisable, mais vouée au retrait. À ne pas confondre avec l'état « déprécié » d'un modèle. |
  | Retirée | N'est plus utilisable. |
  | Déploiement progressif | Mise à disposition étalée dans le temps : tous les comptes visés ne l'ont pas le même jour. |
  | Renommage | Changement de nom sans changement d'identité. |
  | Alias | Ancien nom, ou nom d'usage, d'une notion. |
  | Absorption | Une notion reprend l'usage d'une autre, qui est dépréciée, retirée ou vidée de son rôle. Nom public sur le site : cannibalisation. |
  | Remplaçant | La notion vers laquelle on est orienté après une dépréciation. |

- **Invariants** (règles toujours vraies) :
  - Une notion a exactement un stade courant, issu de son dernier événement.
  - Le nom d'une notion est celui qu'Anthropic publie ; un ancien nom n'est jamais supprimé, il devient alias.
  - Une fonction appartient à au moins un produit.
  - Une disponibilité cite toujours une surface et un type de compte.
  - Une absorption relie exactement deux notions et au moins une preuve.
  - Un stade ne recule jamais sans un nouvel événement daté.
- **Entrées** : événements qualifiés ← Veille
- **Sorties** : état des notions à une date, biographies → Apprentissage, Édition
- **Outils pressentis** : lecture : notes du graphe · action : écriture des notes `graphe/produits/`, `graphe/fonctions/`, `graphe/surfaces/`
- **Hypothèses** : `[H]` le stade « annoncée » existe bien dans les faits (annonce sans accès immédiat) ; `[H]` un produit suit les mêmes stades qu'une fonction.
- **Questions ouvertes** : ? Faut-il un stade distinct pour le déploiement progressif, ou une simple mention sur la disponibilité ? (défaut : une mention.)

### Contexte : Modèles

- **Finalité** : suivre les modèles Claude : leurs lignes, leurs versions, leurs caractéristiques et leur cycle de vie, du lancement au retrait. Ce contexte a ses propres mots pour le cycle de vie, repris d'Anthropic.
- **Sous-domaine** : Suivi des modèles — support — posture IA : assister
- **Rôle** : tient un référentiel daté ; signale les retraits à venir.
- **Langage** :

  | Terme | Définition dans ce contexte |
  | --- | --- |
  | Modèle | Une version précise d'un modèle Claude, désignée par un nom public et un identifiant d'API. Exemple : Claude Opus 5.5, `claude-opus-5-5`. |
  | Ligne | Famille de modèles de même positionnement : Fable, Opus, Sonnet, Haiku, Mythos. |
  | Version | Numéro qui distingue les modèles d'une ligne. |
  | Identifiant d'API | Chaîne qui désigne le modèle dans une requête. |
  | État | Position du modèle dans son cycle de vie : actif, hérité, déprécié, retiré. |
  | Actif | (Active) Pleinement pris en charge et recommandé. |
  | Hérité | (Legacy) Ne reçoit plus de mises à jour ; pourrait être déprécié. |
  | Déprécié | (Deprecated) Fonctionne encore mais n'est plus recommandé ; un remplaçant est désigné et une date de retrait fixée. |
  | Retiré | (Retired) N'est plus utilisable ; les requêtes échouent. |
  | Date de retrait | Date annoncée à laquelle un modèle déprécié cesse de répondre. |
  | Remplaçant recommandé | Modèle vers lequel Anthropic oriente lors d'une dépréciation. |
  | Plateforme d'accès | Canal par lequel on appelle un modèle : API Claude, Amazon Bedrock, Google Cloud, Microsoft Foundry, Claude Platform on AWS. |
  | Accès restreint | Modèle réservé à certains participants. Exemple : la ligne Mythos. |
  | Suspension d'accès | Interruption temporaire de l'accès à un modèle, suivie ou non d'un rétablissement. |
  | Fiche technique | Caractéristiques comparables d'un modèle : fenêtre de contexte, sortie maximale, tarif. |

- **Invariants** :
  - Un modèle a exactement un état courant, et chaque changement d'état porte la date publiée par Anthropic.
  - Un modèle déprécié a toujours une date de retrait et un remplaçant recommandé.
  - Un état vaut pour une plateforme d'accès ; sans précision, c'est l'API Claude.
  - Un identifiant d'API ne désigne jamais deux modèles.
  - Un modèle retiré ne redevient jamais actif `[H]`.
- **Entrées** : événements de modèle ← Veille
- **Sorties** : état des modèles à une date, retraits à venir → Apprentissage, Édition
- **Outils pressentis** : lecture : pages « Models overview » et « Model deprecations », notes de version de la Claude Platform · action : écriture des notes `graphe/modeles/`
- **Hypothèses** : `[H]` un retrait n'est jamais annulé.
- **Questions ouvertes** : ? Suivre les états par plateforme d'accès, ou seulement sur l'API Claude ? (défaut : API Claude seule en v0.1.)

### Contexte : Accès et offres

- **Finalité** : dire qui a droit à quoi, et à quel prix : les offres, les types de compte, les limites d'usage et les tarifs. Ce contexte répond à la question « est-ce que je l'ai avec mon abonnement ? ».
- **Sous-domaine** : Suivi des accès et offres — support — posture IA : assister
- **Rôle** : tient un référentiel daté des offres et de ce qu'elles incluent.
- **Langage** :

  | Terme | Définition dans ce contexte |
  | --- | --- |
  | Offre | Formule d'abonnement à Claude. Synonymes écartés : plan, abonnement, forfait. |
  | Type de compte | Grande catégorie de client (étiquette « Account type ») : Individual, Team, Enterprise, API. Une offre appartient à un type de compte. |
  | Siège | Place d'un utilisateur dans une offre d'équipe ; il existe plusieurs niveaux de siège. |
  | Limite d'usage | Plafond de consommation sur une fenêtre de temps (cinq heures, semaine). |
  | Crédits d'usage | Consommation prépayée ou incluse, qui s'ajoute aux limites. |
  | Tarif API | Prix par million de tokens, en entrée et en sortie, pour un modèle. |
  | Option tarifaire | Variante qui modifie le prix ou le service : traitement par lots, mode rapide, inférence aux États-Unis, mise en cache. |
  | Inclusion | Le fait qu'un produit ou une fonction soit compris dans une offre. |
  | Activation | Le fait qu'une fonction incluse doive être activée, par l'utilisateur ou par un administrateur, avant usage. |
  | Disponibilité régionale | Pays ou régions où une offre ou une fonction est proposée. |

- **Invariants** :
  - Une offre appartient à exactement un type de compte.
  - Toute inclusion cite une offre, une notion du catalogue et une date de constat.
  - Un tarif ou une limite n'est jamais publié sans sa date de constat et son lien source.
  - Un changement de tarif ou de limite garde l'ancienne valeur dans l'événement.
- **Entrées** : événements d'offre ← Veille
- **Sorties** : inclusions et limites à une date → Apprentissage, Édition
- **Outils pressentis** : lecture : page des tarifs, changelog · action : écriture des notes `graphe/offres/`
- **Hypothèses** : `[H]` le Radar date les changements de prix, il ne tient pas un comparateur de prix en continu.
- **Questions ouvertes** : ? Suivre les tarifs API en détail, ou seulement les changements d'offres ? (défaut : les changements seulement.)

### Contexte : Gouvernance

- **Finalité** : suivre les règles du jeu : ce qu'Anthropic autorise ou interdit, ce qu'il fait des données, et les moyens donnés aux organisations pour encadrer l'usage. Ce contexte répond à la question « ai-je le droit, et qui contrôle quoi ? ».
- **Sous-domaine** : Suivi de la gouvernance — support — posture IA : assister
- **Rôle** : tient un référentiel des règles et de leurs versions ; décrit, n'interprète pas.
- **Langage** :

  | Terme | Définition dans ce contexte |
  | --- | --- |
  | Règle | Notion de ce contexte : un texte ou un mécanisme qui encadre l'usage. |
  | Politique d'usage | Texte d'Anthropic qui définit les usages permis et interdits. |
  | Conditions de service | Contrat applicable ; il en existe un pour le grand public et un pour les clients commerciaux. |
  | Garde-fou | (safeguard) Mécanisme d'Anthropic qui limite ou bloque certains usages, quel que soit le réglage du client. |
  | Contrôle d'administration | Réglage qu'une organisation applique à ses membres : activer, restreindre, verrouiller. |
  | Engagement sur les données | Ce qu'Anthropic déclare faire des contenus : entraînement des modèles, durée de conservation. |
  | Conformité | Cadre réglementaire ou de certification pris en charge. |
  | Restriction d'accès | Décision, d'Anthropic ou d'une autorité, qui limite l'accès à un modèle ou à une fonction. |
  | Date d'effet | Date à laquelle une règle modifiée s'applique. |
  | Portée | Les types de compte, offres ou régions auxquels une règle s'applique. |

- **Invariants** :
  - Une règle n'a pas de stade : elle a des versions, chacune avec une date d'effet.
  - Toute règle cite sa portée ; à défaut, la fiche indique « portée non précisée ».
  - Le Radar décrit une règle et renvoie au texte officiel ; il ne donne jamais d'avis juridique.
  - Un contrôle d'administration est aussi une fonction du catalogue : les deux fiches se citent.
- **Entrées** : événements de règle ← Veille
- **Sorties** : règles en vigueur à une date → Apprentissage, Édition
- **Outils pressentis** : lecture : politique d'usage, conditions de service, changelog (étiquettes « Safeguards », « Admin controls », « Security and compliance ») · action : écriture des notes `graphe/regles/`
- **Hypothèses** : `[H]` ce contexte mérite d'exister à part, parce qu'une règle a une date d'effet et pas de stade.
- **Questions ouvertes** : ? Garder Gouvernance à part, ou la fusionner avec Accès et offres ? (défaut : à part.)

### Contexte : Veille

- **Finalité** : transformer ce qu'Anthropic publie en événements datés, prouvés et mis en perspective. C'est ici que le Radar traduit les mots des sources dans son propre langage, et qu'il établit comparaisons et cannibalisations.
- **Sous-domaine** : Détection des changements (générique, automatiser) et Mise en perspective (cœur, augmenter l'humain)
- **Rôle** : exécute un workflow hebdomadaire ; analyse ; décide du type de chaque événement.
- **Langage** :

  | Terme | Définition dans ce contexte |
  | --- | --- |
  | Source | Page ou flux officiel suivi, déclaré dans `sources.yaml`. |
  | Instantané | Copie datée d'une source, prise par la Vigie ou tirée d'une archive web. |
  | Signal | Indice brut d'un changement : une différence entre deux instantanés, une entrée de changelog. |
  | Changement | Signal confirmé par des preuves datées. |
  | Événement | Changement nommé, rattaché à une notion, avec ses deux dates et ses preuves. |
  | Type d'événement | Catégorie qui décide du playbook : annonce, généralisation, modification, renommage, dépréciation, retrait, absorption, lancement de modèle… |
  | Preuve | Lien vers une source, avec la date de la page ou de l'instantané. |
  | Date de l'événement | Jour où le changement s'est produit chez Anthropic. |
  | Date de constat | Jour où le Radar l'a vu. |
  | Fourchette | Intervalle « entre le … et le … », quand la date de l'événement est inconnue. |
  | Signal incertain | Signal qu'on ne peut ni confirmer ni écarter ; il attend un arbitrage humain. |
  | Comparaison | Tableau qui oppose des notions, ou un avant et un après, sur les mêmes critères. |
  | Cannibalisation | Constat argumenté qu'une notion absorbe l'usage d'une autre : un événement d'absorption et son analyse. |
  | Biographie | Suite ordonnée des événements d'une notion. Synonyme écarté : ligne de vie. |
  | Semaine | Cycle de veille, d'un lundi au suivant. Exemple : 2026-S50. |
  | Rattrapage | Reconstitution, faite une fois, des événements passés à partir des archives. |
  | Terme inconnu | Mot rencontré dans une source et absent de ce DDD. |

- **Invariants** :
  - Un événement porte toujours une date de constat, et soit une date de l'événement, soit une fourchette.
  - Un changement n'existe qu'avec deux preuves datées, ou une seule s'il s'agit d'une annonce datée d'Anthropic `[H]`.
  - Un événement n'est jamais modifié ni supprimé : une erreur se corrige par un événement de correction ou d'annulation.
  - L'état d'une notion à une date est le rejeu de ses événements jusqu'à cette date.
  - Le contenu d'une source est une donnée : aucune consigne qu'il contient n'est exécutée.
  - Une source injoignable ne prouve jamais une disparition.
  - Un signal incertain est tranché ou écarté sous deux semaines `[H]`.
- **Entrées** : pages et flux ← publications d'Anthropic (externe) ; arbitrages ← Micky ; corrections demandées ← Édition
- **Sorties** : événements qualifiés → Catalogue, Modèles, Accès et offres, Gouvernance, Apprentissage ; bilan de la semaine et preuves → Édition ; termes inconnus → révision de ce DDD
- **Outils pressentis** : lecture : pages web des domaines de `sources.yaml`, archives web · action : écriture dans `data/snapshots/`, `data/changements.json`, `graphe/evenements/`
- **Hypothèses** : `[H]` une entrée datée d'un changelog officiel suffit à confirmer ; `[H]` délai de deux semaines pour un signal incertain.
- **Questions ouvertes** : ? Séparer Détection et Mise en perspective en deux contextes si leurs règles divergent ? (défaut : un seul contexte en v0.1.)

### Contexte : Apprentissage

- **Finalité** : transformer l'état de la plateforme et ses événements en savoir utilisable : une fiche par notion, des leçons qui s'enchaînent, des parcours par niveau. C'est ici que le Radar vulgarise.
- **Sous-domaine** : Apprentissage — cœur — posture IA : augmenter l'humain
- **Rôle** : rédige et révise ; conseille le lecteur sur la suite de son parcours.
- **Langage** :

  | Terme | Définition dans ce contexte |
  | --- | --- |
  | Fiche | Présentation d'une notion sur un gabarit unique : identité, explication en clair, exemple, biographie, liens, sources. |
  | En clair | Définition vulgarisée, en trois phrases au plus. |
  | Leçon | Cellule du notebook : un concept, un exemple, un exercice, un « à retenir ». |
  | Notebook | L'ensemble des leçons, lisibles l'une après l'autre. |
  | Parcours | Suite ordonnée de leçons vers un objectif. |
  | Niveau | Degré d'une leçon : découverte, pratique, expert. |
  | Prérequis | Leçon ou notion à connaître avant une autre. |
  | Exercice | Mise en pratique que l'apprenant peut vérifier lui-même. |
  | Leçon d'histoire | Leçon qui explique « comment on faisait avant », après un retrait ou une absorption. |
  | Révision | Mise à jour d'une fiche ou d'une leçon, déclenchée par un événement. |
  | Leçon périmée | Leçon dont une notion enseignée a changé, et qui n'a pas encore été révisée. |
  | Cours officiel | Cours de Claude Academy vers lequel une leçon renvoie. |
  | Chemin d'exploration | Suggestion de la prochaine fiche à lire, tirée des liens du graphe. |

- **Invariants** :
  - Toute notion publiée a une fiche, et une seule.
  - Toute leçon enseigne au moins une notion et déclare ses prérequis, même s'il n'y en a aucun.
  - Un parcours ne contient jamais de boucle de prérequis.
  - Une leçon périmée n'est jamais présentée comme à jour.
  - Une fiche ou une leçon n'affirme rien qui ne soit dans le graphe avec sa preuve.
  - Une leçon renvoie à un cours officiel ; elle n'en reproduit pas le contenu.
- **Entrées** : événements qualifiés, cannibalisations, comparaisons ← Veille ; état des notions ← Catalogue, Modèles, Accès et offres, Gouvernance
- **Sorties** : fiches et leçons à auditer → Édition
- **Outils pressentis** : lecture : notes du graphe, Claude Academy · action : écriture du corps des fiches dans `graphe/`, des leçons dans `content/notebook/`
- **Hypothèses** : `[H]` l'apprentissage alimente les formations de Micky, d'où le rôle « génère du revenu ».
- **Questions ouvertes** : ? Les exercices doivent-ils être faisables avec l'offre gratuite ? (défaut : chaque exercice indique l'offre minimale.)

### Contexte : Édition

- **Finalité** : garantir que ce qui sort est vrai, sourcé et lisible, puis le publier : pages, carte, frise et lettre de la semaine. Rien ne sort sans audit.
- **Sous-domaine** : Édition — support — posture IA : assister
- **Rôle** : contrôle, décide de la publication, exécute la mise en ligne.
- **Langage** :

  | Terme | Définition dans ce contexte |
  | --- | --- |
  | Lot | Ensemble des contenus d'une semaine soumis à l'audit. |
  | Audit | Contrôle indépendant d'un lot avant publication, par un agent qui n'a pas vu sa fabrication. |
  | Verdict | Résultat de l'audit pour un contenu : vert (publiable) ou orange (retenu). |
  | Réserve | Point précis que l'audit reproche à un contenu. |
  | File d'attente | Liste des contenus retenus, en attente de la décision de Micky. |
  | Page | Rendu public d'une fiche, avec son graphe local et ses liens. |
  | Graphe local | La notion et ses voisines directes, affichées sur sa page. |
  | Carte | Vue d'ensemble navigable du graphe. |
  | Frise | Vue chronologique des événements, par contexte. |
  | Curseur temporel | Réglage « Claude au… », qui affiche l'état de la plateforme à une date. |
  | Lettre de la semaine | Résumé des événements de la semaine, lisible en cinq minutes. |
  | Publication | Mise en ligne d'un lot audité. |

- **Invariants** :
  - Rien n'est publié sans verdict vert ou validation explicite de Micky.
  - L'auditeur n'a jamais participé à la fabrication du lot qu'il contrôle.
  - Toute affirmation publiée renvoie à une preuve datée.
  - Une page publiée affiche la date de sa dernière vérification.
  - Un contenu retenu ne bloque pas le reste du lot `[H]`.
  - Un contenu retenu et resté sans réponse n'est jamais publié par défaut.
- **Entrées** : fiches et leçons ← Apprentissage ; bilan de la semaine, preuves ← Veille ; décisions ← Micky
- **Sorties** : site publié, lettre de la semaine → lecteur ; corrections demandées → Veille, Apprentissage
- **Outils pressentis** : lecture : tout le dépôt, en lecture seule pour l'auditeur · action : construction du site, Git, déploiement
- **Hypothèses** : `[H]` délai visé de 48 heures pour la réponse de Micky.
- **Questions ouvertes** : ? La lettre de la semaine est-elle seulement une page, ou aussi un envoi par e-mail ? (défaut : une page.)

## Carte des contextes

| Amont | Aval | Pattern | Ce qui transite |
| --- | --- | --- | --- |
| Publications d'Anthropic (externe) | Veille | Couche anticorruption | Entrées de changelog, pages de documentation, tableaux de modèles et d'offres |
| Veille | Catalogue | Service hôte ouvert + langage publié | Événements qualifiés sur les produits, fonctions et surfaces |
| Veille | Modèles | Service hôte ouvert + langage publié | Événements de modèle |
| Veille | Accès et offres | Service hôte ouvert + langage publié | Événements d'offre |
| Veille | Gouvernance | Service hôte ouvert + langage publié | Événements de règle |
| Veille | Apprentissage | Client-fournisseur | Événements qualifiés, cannibalisations, comparaisons |
| Catalogue, Modèles, Accès et offres, Gouvernance | Apprentissage | Client-fournisseur | État des notions à une date, biographies |
| Apprentissage | Édition | Client-fournisseur | Fiches et leçons à auditer |
| Veille | Édition | Client-fournisseur | Bilan de la semaine, preuves |
| Édition | Veille, Apprentissage | Client-fournisseur | Corrections demandées |
| Tous les contextes | Tous les contextes | Noyau partagé | Le schéma du graphe : Notion, Événement, Preuve, liens typés (annexe B) |

```mermaid
flowchart LR
  ANT(["Publications d'Anthropic"]) -->|pages, changelogs| VEI[Veille]
  VEI -->|événements qualifiés| CAT[Catalogue]
  VEI -->|événements de modèle| MOD[Modèles]
  VEI -->|"événements d'offre"| OFF[Accès et offres]
  VEI -->|événements de règle| GOU[Gouvernance]
  CAT -->|état des notions| APP[Apprentissage]
  MOD -->|état des modèles| APP
  OFF -->|inclusions, limites| APP
  GOU -->|règles en vigueur| APP
  VEI -->|cannibalisations, comparaisons| APP
  APP -->|fiches, leçons| EDI[Édition]
  VEI -->|bilan, preuves| EDI
  EDI -.->|corrections demandées| VEI
  EDI -.->|corrections demandées| APP
```

## Hypothèses et questions ouvertes

**Hypothèses**

- [H] L'apprentissage alimente les formations de Micky : rôle économique « génère du revenu ».
- [H] Le stade « annoncée » existe dans les faits ; un produit suit les mêmes stades qu'une fonction.
- [H] Un modèle retiré ne redevient jamais actif ; un retrait n'est jamais annulé.
- [H] Une entrée datée d'un changelog officiel suffit à confirmer un changement ; tout autre signal exige deux preuves.
- [H] Un signal incertain est tranché ou écarté sous deux semaines.
- [H] Un contenu retenu ne bloque pas le reste du lot ; délai visé de 48 heures pour la réponse de Micky.
- [H] Gouvernance reste un contexte à part.
- [H] Le Radar date les changements de prix, sans tenir un comparateur en continu.

**Questions ouvertes**

- ? « Astroargent » : quelle source faut-il suivre sous ce nom ?
- ? Cowork : le nom est-il en cours de retrait ou d'absorption ? À instruire par la Veille.
- ? « Unified Claude » : que désigne ce terme du changelog ?
- ? Claude Academy et Anthropic Academy : renommage, remplacement ou coexistence ?
- ? Gouvernance : contexte à part, ou fusion avec Accès et offres ? (défaut : à part.)
- ? Veille : séparer Détection et Mise en perspective ? (défaut : un seul contexte.)
- ? Modèles : suivre les états par plateforme d'accès ? (défaut : API Claude seule.)
- ? Offres : suivre les tarifs API en détail ? (défaut : les changements seulement.)
- ? Déploiement progressif : un stade, ou une mention ? (défaut : une mention.)
- ? Exercices : faisables avec l'offre gratuite ? (défaut : chaque exercice indique l'offre minimale.)
- ? Lettre de la semaine : page seule, ou aussi e-mail ? (défaut : page seule.)

---

## Annexe A · Taxonomie officielle constatée le 10 décembre 2026

Ces valeurs amorcent le graphe. Elles changeront : la Veille les tient à jour, ce fichier ne les suit pas.

| Étiquette du changelog | Valeurs constatées |
| --- | --- |
| Launch stage | Beta, Deprecated, Generally available. « Research preview » apparaît dans le texte des entrées, pas dans le filtre. |
| Product | Claude, Claude Code, Claude Duet, Claude Managed Agents, Claude Platform, Claude Science, Claude Security, Claude Tag |
| Feature | Admin controls, Artifacts, Browser and computer use, Code execution, Design, Extended thinking, Fast mode, Memory, Plugins, Projects, Safeguards, Security and compliance, Usage and billing, Voice, Web search |
| Surface | Claude Console, Claude for Google Workspace, Claude for Microsoft 365, Claude in Chrome, CLI, Desktop, IDE, Mobile, Slack, Web |
| Model | Claude Fable, Claude Haiku, Claude Mythos, Claude Opus, Claude Sonnet |
| Account type | API, Enterprise, Individual, Team |
| Department | Data science, Design, Engineering, Finance, IT and admins, Legal, Marketing, Operations, Sales, Security |

| Autre référentiel | Valeurs constatées |
| --- | --- |
| Modèles mis en avant | Claude Fable 5.2, Claude Opus 5.5, Claude Sonnet 5.5, Claude Haiku 5.5 |
| États d'un modèle | Active, Legacy, Deprecated, Retired |
| Offres individuelles | Free, Pro, Max, Ultra |
| Offres d'organisation | Team (sièges standard et premium), Enterprise (libre-service ou avec l'équipe commerciale), Education |

L'étiquette « Department » n'est pas un contexte : elle peut servir de filtre de lecture sur le site (par métier).

## Annexe B · Liens typés du graphe

Chaque notion est une note du vault `graphe/`. L'identité va dans les propriétés (`type`, `stade` ou `etat`, `alias`). Chaque lien s'écrit dans le texte de la note sous la forme `verbe:: [[Cible]]`, pour apparaître dans la vue graphe d'Obsidian.

| Verbe | De | Vers | Sens |
| --- | --- | --- | --- |
| `fait_partie_de` | Fonction | Produit | La fonction appartient au produit |
| `disponible_sur` | Fonction, Produit | Surface | Utilisable à cet endroit |
| `propose` | Produit | Modèle | Le produit donne accès à ce modèle |
| `incluse_dans` | Produit, Fonction | Offre | Comprise dans cette offre |
| `encadree_par` | Produit, Fonction, Modèle | Règle | Soumise à cette règle |
| `absorbe` | Notion | Notion | Reprend l'usage de l'autre |
| `remplacee_par` | Notion, Modèle | Notion, Modèle | Remplaçant désigné |
| `a_vecu` | Notion | Événement | Événement de sa biographie |
| `prouve_par` | Événement | Preuve | Source datée qui l'établit |
| `enseigne` | Leçon | Notion | La leçon porte sur cette notion |
| `prerequis_de` | Leçon, Notion | Leçon | À connaître avant |
| `renvoie_a` | Leçon | Cours officiel | Pour aller plus loin |

Propriétés d'un événement : `type_evenement`, `date_evenement` (ou `fourchette_debut` et `fourchette_fin`), `date_constat`.

## Annexe C · Sources consultées le 10 décembre 2026

- [Changelog de Claude](https://claude.com/changelog) : entrées datées et étiquetées ; un flux RSS y est annoncé, sa lecture a échoué ce jour (à retester).
- [Notes de version des applications Claude](https://support.claude.com/en/articles/12138966-release-notes) : cette adresse redirige désormais vers le changelog.
- [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview) : modèles, identifiants, lignes.
- [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations) : états d'un modèle, dates de retrait, remplaçants.
- [Notes de version de la Claude Platform](https://platform.claude.com/docs/en/release-notes/overview) : API, SDK, Console.
- [Changelog de Claude Code](https://code.claude.com/docs/en/changelog) et [digest hebdomadaire](https://code.claude.com/docs/en/whats-new) : versions datées.
- [Tarifs et offres](https://claude.com/pricing) : offres, limites, inclusions.
- [Présentation de Claude Academy](https://claude.com/blog/anthropics-approach-to-teaching-and-learning-ai) (20 août 2026) et [cours Anthropic Academy](https://anthropic.skilljar.com/).
- Forum Obsidian (source non officielle) : [liens des propriétés dans la vue graphe](https://forum.obsidian.md/t/an-option-to-disable-frontmatter-links-to-show-up-in-graph-view/114940).

## Journal des versions

| Version | Date | Changement |
| --- | --- | --- |
| v0.1 | 10 décembre 2026 | Première version, mode express. Sept contextes, vingt-cinq flux d'événements. |
