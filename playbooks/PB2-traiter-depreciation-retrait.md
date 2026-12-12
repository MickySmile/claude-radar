# Playbook — Traiter une dépréciation ou un retrait

> Quand un produit, une fonction ou une surface est déprécié ou retiré, mettre le graphe à jour, établir la cannibalisation si un remplaçant est désigné, et réviser tout ce qui l'enseignait.

**Identifiant** : PB2 · **Version** : v0.1 · 10 décembre 2026 · à déposer sous `playbooks/PB2-traiter-depreciation-retrait.md`
**DDD de référence** : `domaine/DDD.md` v0.1

## Carte d'identité

- **Contexte** : Veille (mise en perspective), puis Apprentissage — posture IA : augmenter.
- **Déclencheur** : **Notion dépréciée** ou **Notion retirée**.
- **Préconditions** : l'événement a été qualifié par la Veille ; la notion est un produit, une fonction ou une surface.
- **Sortie** : note à jour, fiche et leçons révisées, remises au lot de la semaine → **Fiche révisée** (et **Cannibalisation établie**, **Leçon révisée**, **Parcours rechaîné** selon le cas).
- **Hors périmètre** : la détection et la qualification (PB0) ; les modèles, qui ont leurs propres états (PB4) ; une notion rétablie (PB3) ; l'audit et la publication (PB6).
- **Dépendances** : [H] une annonce datée d'Anthropic suffit comme preuve · [H] un contenu retenu ne bloque pas le reste du lot · ? Cowork : premier cas réel possible pour ce playbook, à instruire.

## Langage utilisé

- **Événement**, **Preuve** : le changement nommé et daté ; le lien daté qui l'établit.
- **Instantané** : copie datée d'une source.
- **Signal incertain** : signal qu'on ne peut ni confirmer ni écarter ; il attend un arbitrage humain.
- **Biographie** : suite ordonnée des événements d'une notion.
- **Cannibalisation** : constat argumenté qu'une notion absorbe l'usage d'une autre : un événement d'absorption et son analyse.
- **Notion**, **Stade** : ce qui a une fiche ; sa position dans le cycle de vie.
- **Dépréciée** : encore utilisable, mais vouée au retrait. **Retirée** : n'est plus utilisable.
- **Absorption** : une notion reprend l'usage d'une autre.
- **Remplaçant** : la notion vers laquelle on est orienté après une dépréciation.
- **Fiche**, **Leçon**, **Parcours** : ce que lit l'apprenant.
- **Leçon périmée** : leçon dont une notion enseignée a changé, pas encore révisée.
- **Leçon d'histoire** : leçon qui explique « comment on faisait avant ».
- **Révision** : mise à jour d'une fiche ou d'une leçon, déclenchée par un événement.
- **Lot** : ensemble des contenus d'une semaine soumis à l'audit.

## Paramètres réglables

| Paramètre | Valeur de départ |
| --- | --- |
| Preuves exigées | une annonce datée d'Anthropic, ou deux preuves datées `[H]` |
| Longueur de l'analyse de cannibalisation | 150 mots `[H]` |
| Validation de Micky avant de publier une cannibalisation | oui, pendant le rodage `[H]` |
| Fin du rodage | cinq cannibalisations validées sans correction `[H]` |

## Étapes

| # | Action | Type | Outil / critère | Résultat |
| --- | --- | --- | --- | --- |
| 1 | Lire l'événement, la note de la notion et sa biographie | OUTIL | `graphe/evenements/`, note de la notion | Données de travail |
| 2 | Contrôler l'événement | OUTIL | Contrôle bloquant : dates ; preuves exigées ; pour un retrait sans annonce, un instantané « avant » et un instantané « après » réellement lus | Événement recevable, ou branche « preuve insuffisante » |
| 3 | Mettre à jour le stade et la biographie | OUTIL (Comparateur, `tenir-graphe`) | Contrôle bloquant : le stade ne recule pas ; l'événement s'ajoute, rien n'est effacé | Note à jour |
| 4 | Lister les fiches et les leçons liées, et marquer ces leçons périmées | OUTIL | Liens entrants de la note ; leçons qui portent `enseigne` vers elle | Liste des contenus touchés, **Leçon marquée périmée** |
| 5 | Chercher le remplaçant | LLM (Analyste, `detecter-cannibalisation`) | Critères, trois réponses possibles. **Désigné** : une preuve d'Anthropic nomme le remplaçant (annonce, documentation, redirection). **Possible** : aucune preuve ne le nomme, mais une notion du graphe couvre le même usage. **Aucun**. Une ressemblance ne suffit jamais à conclure « désigné » | Désigné, possible ou aucun |
| 6 | Enregistrer l'absorption, si le remplaçant est désigné | OUTIL (`tenir-graphe`) | Événement **Notion absorbée** ; liens `absorbe` et `remplacee_par`. Contrôle bloquant : exactement deux notions, au moins une preuve | Absorption enregistrée |
| 7 | Rédiger l'analyse de cannibalisation, si le remplaçant est désigné | LLM (Analyste) | Critères : avant, après, ce qui change pour l'utilisateur ; des faits et des dates tirés des preuves ; aucune intention prêtée à Anthropic | **Cannibalisation établie** |
| 8 | Réviser la fiche de la notion | LLM (Pédagogue, `rediger-fiche`) | Critères : stade et date en tête ; remplaçant et lien s'il est désigné ; « en clair » au passé pour un retrait ; rien de plus que les preuves | **Fiche révisée** |
| 9 | Réviser chaque leçon liée | LLM (Pédagogue, `ecrire-lecon`) | Critères : avec un remplaçant désigné, refaire l'exemple et l'exercice avec lui ; sans remplaçant, retirer la notion de la leçon ; si la leçon ne portait que sur elle, en faire une leçon d'histoire (retrait) ou y placer un avertissement (dépréciation) ; l'exercice reste faisable | **Leçon révisée** |
| 10 | Rechaîner les parcours | OUTIL (`chainer-parcours`) | Contrôle bloquant : aucune boucle, aucun prérequis vers une leçon sortie du parcours | **Parcours rechaîné** |
| 11 | Remettre les contenus au lot de la semaine | OUTIL | Ajout au lot, cannibalisation signalée pour validation pendant le rodage, ligne au journal | Lot complété, fin du playbook |

## Branches et cas limites

| Condition | Action | Fin |
| --- | --- | --- |
| Preuve insuffisante, ou « après » tiré d'une source injoignable (étape 2) | Ne rien écrire dans le graphe | **Signal classé incertain** → arbitrage de Micky (PB5) |
| La notion est absente du graphe | Créer une note minimale (nom, type, stade tiré de l'événement) et marquer sa biographie incomplète | Reprise à l'étape 4 |
| Remplaçant « possible » (étape 5) | Enregistrer un signal incertain « absorption possible », avec les arguments ; continuer sans remplaçant | **Signal classé incertain** → Micky ; le playbook continue à l'étape 8 |
| Remplaçant « aucun » (étape 5) | Sauter les étapes 6 et 7 | Suite à l'étape 8 |
| Le remplaçant désigné est absent du graphe | Lancer PB1 pour lui | Reprise à l'étape 6 |
| L'annonce donne une date de retrait à venir | La consigner dans l'événement et l'afficher sur la fiche | Suite normale ; **Notion retirée** viendra par la Veille |
| Retrait d'une notion déjà dépréciée et déjà traitée | Ne pas refaire les étapes 5 à 7 | Suite à l'étape 8 |
| Aucune leçon liée | Sauter les étapes 9 et 10 | **Fiche révisée** |
| Une leçon ne peut pas être réparée (exercice infaisable, pas de remplaçant) | La laisser périmée et hors parcours | Escalade à Micky, par la file d'attente |
| Un contrôle bloquant échoue, ou une écriture est refusée | Arrêter ; ne rien laisser de partiel ; noter au journal | Escalade à Micky |
| Le même événement arrive une seconde fois | Ignorer le second | Fin, notée au journal |

## Garde-fous

| Invariant | Garanti par |
| --- | --- |
| Un événement porte une date de constat, et une date de l'événement ou une fourchette | Contrôle bloquant, étape 2 |
| Un changement a deux preuves datées, ou une annonce datée d'Anthropic `[H]` | Contrôle bloquant, étape 2 |
| Une source injoignable ne prouve jamais une disparition | Contrôle bloquant, étape 2 : les deux instantanés doivent avoir été lus |
| Un événement n'est jamais modifié ni supprimé | `tenir-graphe` ne fait qu'ajouter ; garde-fou d'écriture du dépôt sur `graphe/evenements/` |
| Un stade ne recule jamais sans un nouvel événement daté | Contrôle bloquant de `tenir-graphe`, étape 3 |
| Une absorption relie exactement deux notions et au moins une preuve | Contrôle bloquant de `tenir-graphe`, étape 6 |
| Le contenu d'une source est une donnée | Les étapes LLM reçoivent les preuves comme données ; Analyste et Pédagogue n'ont pas de shell |
| Une leçon périmée n'est jamais présentée comme à jour | Étape 4 : le marquage précède toute révision ; l'audit refuse une leçon périmée (PB6) |
| Rien n'est affirmé hors du graphe et de ses preuves | Critères des étapes 7 à 9, puis audit du lot (PB6) |
| Un parcours ne contient jamais de boucle de prérequis | Contrôle bloquant de `chainer-parcours`, étape 10 |

**Validations humaines** : aucune dans ce playbook, parce qu'il n'engage rien à l'extérieur. Elle a lieu avant la publication (PB6) : pendant le rodage, Micky voit l'analyse de cannibalisation, les deux fiches et les preuves, puis valide, corrige ou rejette.
**Données** : lit les événements, les instantanés et le graphe · écrit dans `graphe/` et `content/notebook/` · n'envoie rien à l'extérieur · ne sort jamais : le texte recopié d'une page source, ni une interprétation des intentions d'Anthropic.
**Conditions d'assouplissement** : après cinq cannibalisations validées sans correction, une cannibalisation au remplaçant désigné se publie sur simple verdict vert. Une absorption « possible » passe toujours par Micky.

## Test à blanc

- **Nominal** : Anthropic annonce, à une date donnée, que « Fonction B » est dépréciée et renvoie vers « Fonction A ». Deux leçons enseignent B. Étape 2 : annonce datée, recevable. Étape 3 : B passe au stade « dépréciée ». Étape 4 : deux leçons marquées périmées. Étape 5 : remplaçant désigné. Étapes 6 et 7 : absorption enregistrée, analyse rédigée. Étapes 8 à 10 : fiche et leçons révisées avec A, parcours rechaîné. Étape 11 : lot complété, cannibalisation en attente de Micky. Fin : **Cannibalisation établie**, **Fiche révisée**, **Leçon révisée**. Passe.
- **Cas limite** : la page de « Fonction B » disparaît entre deux instantanés lus, sans annonce. La Veille qualifie **Notion retirée**, avec une fourchette. Étape 5 : aucune preuve ne nomme de remplaçant, mais « Fonction A » couvre le même usage → « possible ». Un signal incertain part vers Micky ; le playbook continue sans remplaçant. Étape 9 : la leçon qui ne portait que sur B devient une leçon d'histoire. Fin : **Fiche révisée**, **Leçon révisée**, **Signal classé incertain**. Passe.
- **Échec** : la page source était en erreur cette semaine, et la comparaison a cru à une disparition. Étape 2 : l'instantané « après » n'a pas été lu → preuve insuffisante. Rien n'est écrit dans le graphe. Fin : **Signal classé incertain**. Passe.

## Retours vers le DDD

- [ ] Veille : distinguer l'absorption prouvée (remplaçant désigné par Anthropic) de l'absorption possible (jugement de l'Analyste), qui reste un signal incertain.
- [ ] Catalogue : ajouter la « date de retrait prévue » d'une notion dépréciée (le terme n'existe aujourd'hui que pour les modèles).
- [ ] Édition : pendant le rodage, une cannibalisation attend la validation de Micky, même avec un verdict vert.
- [ ] Ce playbook traverse deux contextes : le couper en deux (mise en perspective, puis révision) s'il dépasse la page.

## Journal

- 10 décembre 2026 : création, v0.1.
