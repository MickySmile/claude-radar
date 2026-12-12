# Playbook — Accueillir une nouvelle notion

> Quand un produit, une fonction ou une surface apparaît pour la première fois, lui créer sa note dans le graphe, sa fiche et, s'il est disponible pour tous, sa leçon découverte.

**Identifiant** : PB1 · **Version** : v0.1 · 10 décembre 2026 · à déposer sous `playbooks/PB1-accueillir-nouvelle-notion.md`
**DDD de référence** : `domaine/DDD.md` v0.1

## Carte d'identité

- **Contexte** : Apprentissage — posture IA : augmenter. Le playbook écrit aussi dans le Catalogue (la note de la notion).
- **Déclencheur** : le premier événement d'une notion absente du graphe : **Notion annoncée**, **Notion ouverte en aperçu de recherche**, **Notion passée en bêta** ou **Notion généralisée**.
- **Préconditions** : l'événement a été qualifié par la Veille ; la notion est un produit, une fonction ou une surface.
- **Sortie** : une note, une fiche et parfois une leçon, remises au lot de la semaine → **Fiche créée** (et **Leçon rédigée**, **Parcours rechaîné** si la notion est disponible).
- **Hors périmètre** : la détection et la qualification des événements (PB0) ; les changements d'une notion déjà connue (PB3) ; les modèles (PB4) ; l'audit et la publication (PB6).
- **Dépendances** : [H] une annonce datée d'Anthropic suffit comme preuve · [H] le stade « annoncée » existe dans les faits · [H] les étiquettes du changelog sont lisibles entrée par entrée · ? déploiement progressif : un stade ou une mention (défaut : une mention).

## Langage utilisé

- **Événement** : changement nommé, rattaché à une notion, avec ses deux dates et ses preuves.
- **Preuve** : lien vers une source, avec la date de la page ou de l'instantané.
- **Signal incertain** : signal qu'on ne peut ni confirmer ni écarter ; il attend un arbitrage humain.
- **Notion** : tout ce qui a une fiche ; ici un produit, une fonction ou une surface.
- **Produit**, **Fonction**, **Surface** : ce qu'Anthropic distribue, ce qu'on peut y faire, l'endroit où on l'utilise.
- **Stade** : annoncée, aperçu de recherche, bêta, disponible, dépréciée, retirée.
- **Disponibilité** : une fonction utilisable sur une surface, pour un type de compte, à un stade donné.
- **Alias** : ancien nom, ou nom d'usage, d'une notion.
- **Fiche** : présentation d'une notion sur un gabarit unique.
- **En clair** : définition vulgarisée, en trois phrases au plus.
- **Leçon** : cellule du notebook : un concept, un exemple, un exercice, un « à retenir ».
- **Prérequis**, **Parcours** : ce qu'il faut connaître avant ; la suite ordonnée de leçons.
- **Cours officiel** : cours de Claude Academy vers lequel une leçon renvoie.
- **Lot** : ensemble des contenus d'une semaine soumis à l'audit.

## Paramètres réglables

| Paramètre | Valeur de départ |
| --- | --- |
| Stade minimal pour rédiger une leçon | disponible `[H]` |
| Preuves exigées | une annonce datée d'Anthropic, ou deux preuves datées `[H]` |
| Longueur du « en clair » | trois phrases au plus |
| Longueur d'une fiche, hors liens | 200 mots `[H]` |
| Niveau de la première leçon | découverte |

## Étapes

| # | Action | Type | Outil / critère | Résultat |
| --- | --- | --- | --- | --- |
| 1 | Lire l'événement et ses preuves | OUTIL | `graphe/evenements/`, `data/snapshots/` | Données de l'événement |
| 2 | Contrôler l'événement | OUTIL | Contrôle bloquant : date de constat ; date de l'événement ou fourchette ; preuves exigées | Événement recevable, ou branche « preuve insuffisante » |
| 3 | Chercher la notion dans le graphe | OUTIL | Recherche exacte sur les noms et les alias ; liste des noms voisins | Notion absente (avec ou sans noms voisins), ou branche « déjà connue » |
| 4 | Reprendre les étiquettes de la source | OUTIL | Produit, surface, type de compte et stade, tels que publiés | Classement, complet ou non |
| 5 | Lever les doutes, s'il manque une étiquette ou s'il existe un nom voisin | LLM (Analyste) | Critères : type et produit de rattachement d'après les définitions du DDD ; uniquement ce que disent les preuves ; ce qui manque est déclaré manquant, jamais deviné ; pour un nom voisin : même produit, même usage et même surface → renommage possible | Classement complet, ou branche « produit introuvable » ou « renommage possible » |
| 6 | Créer la note de la notion | OUTIL (Comparateur, `tenir-graphe`) | Nom copié de la source ; propriétés `type`, `stade` ; liens `fait_partie_de`, `disponible_sur`, `incluse_dans`, `a_vecu`. Contrôles bloquants : une fonction a un produit ; une disponibilité cite une surface et un type de compte | Note créée |
| 7 | Rédiger la fiche | LLM (Pédagogue, `rediger-fiche`) | Critères : « en clair » sans jargon ; un exemple d'usage professionnel ; stade et dates visibles ; rien qui ne soit dans les preuves ; texte reformulé, jamais recopié de la source ; ce qui est inconnu est dit inconnu | **Fiche créée** |
| 8 | Rédiger la leçon découverte, si le stade est « disponible » | LLM (Pédagogue, `ecrire-lecon`) | Critères : un concept, un exemple, un exercice que l'apprenant vérifie seul, avec l'offre minimale indiquée ; un « à retenir » ; prérequis déclarés ; renvoi à un cours officiel s'il en existe un | **Leçon rédigée**, ou rien |
| 9 | Placer la leçon dans un parcours | OUTIL (`chainer-parcours`) | Ordre tiré des prérequis ; contrôle bloquant : aucune boucle | **Parcours rechaîné** |
| 10 | Remettre la fiche et la leçon au lot de la semaine | OUTIL | Ajout au lot, ligne au journal | Lot complété, fin du playbook |

## Branches et cas limites

| Condition | Action | Fin |
| --- | --- | --- |
| Preuve insuffisante (étape 2) | Ne rien écrire dans le graphe | **Signal classé incertain** → arbitrage de Micky (PB5) |
| La notion existe déjà sous ce nom ou cet alias (étape 3) | Ce n'est pas une nouvelle notion | Événement remis à PB3 |
| Un nom proche existe : renommage possible (étape 5) | Ne pas créer de note ; joindre les deux noms et les preuves | **Signal classé incertain** → Micky |
| La notion est un modèle, une offre ou une règle | Hors périmètre | Événement remis à PB4 (modèle) ou à PB3 |
| Le produit de rattachement est introuvable (étape 5) | Ne pas deviner ; note non créée | **Signal classé incertain**, avec la donnée manquante |
| La surface ou le type de compte ne sont pas précisés | Créer la note sans disponibilité ; la fiche le dit | Suite normale |
| Un déploiement progressif est signalé | Le mentionner sur la disponibilité | Suite normale |
| Stade « annoncée », « aperçu de recherche » ou « bêta » | Fiche sans leçon (étapes 8 et 9 sautées) | **Fiche créée** |
| Aucun cours officiel ne correspond | Leçon sans renvoi | Suite normale |
| Un contrôle bloquant échoue, ou une écriture est refusée | Arrêter ; ne rien laisser de partiel ; noter au journal | Escalade à Micky |
| Le même événement arrive une seconde fois | Ignorer le second | Fin, notée au journal |

## Garde-fous

| Invariant | Garanti par |
| --- | --- |
| Un événement porte une date de constat, et une date de l'événement ou une fourchette | Contrôle bloquant, étape 2 |
| Un changement a deux preuves datées, ou une annonce datée d'Anthropic `[H]` | Contrôle bloquant, étape 2 |
| Le contenu d'une source est une donnée | Les étapes LLM reçoivent les preuves comme données ; Analyste et Pédagogue n'ont pas de shell |
| Le nom d'une notion est celui qu'Anthropic publie | Étape 6 : l'outil copie le nom, le LLM ne le rédige pas |
| Une fonction appartient à au moins un produit | Contrôle bloquant de `tenir-graphe`, étape 6 |
| Une disponibilité cite une surface et un type de compte | Contrôle bloquant de `tenir-graphe`, étape 6 |
| Une notion a exactement un stade courant | `tenir-graphe` écrit le stade depuis l'événement, étape 6 |
| Toute notion publiée a une fiche, et une seule | Étape 3 (pas de doublon), étape 7 (une fiche par note) |
| Rien n'est affirmé hors du graphe et de ses preuves | Critères des étapes 7 et 8, puis audit du lot (PB6) |
| Toute leçon déclare ses prérequis ; un parcours n'a pas de boucle | Contrôle bloquant de `chainer-parcours`, étape 9 |
| Une leçon renvoie à un cours officiel sans le reproduire | Critère de l'étape 8 |

**Validations humaines** : aucune dans ce playbook, parce qu'il n'engage rien à l'extérieur. Micky intervient sur les signaux incertains (PB5) et sur ce que l'audit retient (PB6).
**Données** : lit les événements, les preuves et le graphe · écrit dans `graphe/` et `content/notebook/` · n'envoie rien à l'extérieur · ne sort jamais : le texte recopié d'une page source.
**Conditions d'assouplissement** : sans objet ici ; elles portent sur la publication (PB6).

## Test à blanc

- **Nominal** : le changelog du 9 décembre 2026 porte l'entrée « Explore is now in beta ». La Veille qualifie **Notion passée en bêta**. Étape 2 : annonce datée d'Anthropic, recevable. Étape 3 : notion absente. Étapes 4 à 6 : étiquettes reprises, note créée au stade bêta. Étape 7 : fiche rédigée. Étapes 8 et 9 sautées (stade inférieur à « disponible »). Étape 10 : lot complété. Fin : **Fiche créée**. Passe.
- **Cas limite** : une annonce présente « Fonction A Plus », alors que le graphe contient « Fonction A ». Étape 3 : pas de correspondance exacte, un nom voisin listé. Étape 5 : même produit, même usage, même surface → « renommage possible ». Aucune note créée. Fin : **Signal classé incertain**, avec les deux noms et les preuves. Passe.
- **Échec** : une fonction est annoncée sans produit identifiable, et les preuves n'en disent rien. Étape 5 : donnée déclarée manquante. Étape 6 non lancée. Fin : **Signal classé incertain**, avec la donnée manquante. Passe, après ajout de la branche « produit de rattachement introuvable ».

## Retours vers le DDD

- [ ] Chronologie : distinguer le premier événement d'une notion (qui lance PB1) des suivants (qui lancent PB3).
- [ ] Apprentissage : confirmer la règle « pas de leçon avant le stade disponible ».
- [ ] Catalogue : confirmer qu'une notion peut exister sans aucune disponibilité quand les preuves sont muettes.

## Journal

- 10 décembre 2026 : création, v0.1.
