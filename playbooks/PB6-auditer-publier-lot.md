# Playbook — Auditer et publier le lot

> À la fin de la semaine, faire contrôler chaque contenu par un auditeur qui ne l'a pas fabriqué, publier ce qui est vert et soumettre le reste à Micky.

**Identifiant** : PB6 · **Version** : v0.1 · 10 décembre 2026 · à déposer sous `playbooks/PB6-auditer-publier-lot.md`
**DDD de référence** : `domaine/DDD.md` v0.1

## Carte d'identité

- **Contexte** : Édition — posture IA : assister.
- **Déclencheur** : commande **Auditer le lot**, lancée à la fin de PB0 → étape 1. Pendant le rodage, le playbook reprend à l'étape 8 quand Micky a décidé.
- **Préconditions** : la semaine est ouverte ; tous les playbooks d'événement sont terminés ; le lot liste ses contenus.
- **Sortie** : le site à jour et la lettre de la semaine → **Semaine publiée** ; les contenus retenus en file d'attente → **Contenu retenu**.
- **Hors périmètre** : la fabrication des contenus (PB1 à PB4) ; l'arbitrage des signaux incertains (PB5) ; la correction d'un contenu rejeté, qui revient au playbook d'origine ; le code du site.
- **Dépendances** : [H] un contenu retenu ne bloque pas le reste du lot · [H] délai visé de 48 heures pour la réponse de Micky · ? lettre de la semaine : page seule ou aussi e-mail (défaut : page seule) · ? hébergement du site, à choisir.

## Langage utilisé

- **Lot** : ensemble des contenus d'une semaine soumis à l'audit.
- **Audit** : contrôle indépendant d'un lot avant publication, par un agent qui n'a pas vu sa fabrication.
- **Verdict** : résultat de l'audit pour un contenu : vert (publiable) ou orange (retenu).
- **Réserve** : point précis que l'audit reproche à un contenu.
- **File d'attente** : liste des contenus retenus, en attente de la décision de Micky.
- **Page** : rendu public d'une fiche, avec son graphe local et ses liens.
- **Lettre de la semaine** : résumé des événements de la semaine, lisible en cinq minutes.
- **Publication** : mise en ligne d'un lot audité.

## Paramètres réglables

| Paramètre | Valeur de départ |
| --- | --- |
| Rodage de la publication : Micky valide chaque lot avant mise en ligne | oui, jusqu'à trois lots publiés sans correction `[H]` |
| Rodage des cannibalisations | réglé dans PB2 (cinq validées sans correction `[H]`) |
| Délai visé pour la réponse de Micky | 48 heures `[H]` |
| Essais de mise en ligne avant escalade | 2 `[H]` |
| Rappel d'un contenu retenu | à chaque semaine |

## Étapes

| # | Action | Type | Outil / critère | Résultat |
| --- | --- | --- | --- | --- |
| 1 | Lire le lot, le bilan et les preuves | OUTIL | `content/veille/AAAA-Sxx.md`, notes du graphe, instantanés | Liste des contenus à auditer |
| 2 | Passer les contrôles automatiques | OUTIL | Par contenu : au moins une preuve datée ; liens internes valides ; gabarit de fiche respecté ; date de dernière vérification ; aucune leçon marquée périmée ; aucune boucle de prérequis | Contenus conformes, ou réserves automatiques |
| 3 | Auditer chaque contenu | LLM (Rédacteur en chef, `auditer-faits`, `controler-lecon`) | Critères : chaque affirmation se retrouve dans une preuve ; noms et dates identiques à la preuve ; aucune intention prêtée à Anthropic ; texte reformulé, non recopié ; l'exercice d'une leçon est faisable tel qu'écrit, avec l'offre indiquée. L'auditeur ne corrige rien : il rend un verdict et ses réserves | Verdict par contenu |
| 4 | Trier le lot | OUTIL (`decider-publication`) | Orange → retenu. Cannibalisation pendant son rodage → retenue. Contenu qui cite un contenu retenu → retenu lui aussi | Liste « à publier », liste « retenus » |
| 5 | Ouvrir une entrée de file d'attente par contenu retenu | OUTIL | Le contenu, ses réserves, ses preuves, la raison (orange, rodage, dépendance) | **Contenu retenu** |
| 6 | Assembler la lettre de la semaine | OUTIL (`lettre-semaine`) | Lignes du bilan des seuls contenus « à publier », sur un modèle fixe ; aucun texte nouveau | Lettre prête |
| 7 | Faire valider la mise en ligne, pendant le rodage | HUMAIN, puis ATTENTE | Voit : les pages nouvelles et modifiées, les verdicts, la lettre · Décide : publier, ou retenir tel contenu. Sans réponse, rien n'est publié | **Contenu validé**, ou attente |
| 8 | Construire le site | OUTIL (Publieur, `construire-site`) | Uniquement les contenus verts ou validés ; jamais `data/snapshots/`. Contrôle bloquant : construction sans erreur | Site construit |
| 9 | Vérifier le site construit | OUTIL | Contrôles bloquants : aucun contenu retenu dans les pages ; liens internes valides ; aucune page supprimée sans événement de retrait ; date de dernière vérification sur chaque page | Site vérifié |
| 10 | Mettre en ligne | OUTIL (Publieur, `publier`) | Commit, envoi au dépôt distant, déploiement ; le jeton reste dans une variable d'environnement | **Semaine publiée** |
| 11 | Clore la semaine | OUTIL | Ligne au journal ; compteurs de rodage mis à jour | Semaine close, fin du playbook |

## Branches et cas limites

| Condition | Action | Fin |
| --- | --- | --- |
| Lot vide (semaine sans événement) | Sauter les étapes 2 à 5 ; lettre « aucun changement constaté », sur modèle fixe | **Semaine publiée** |
| Tous les contenus sont retenus | Ne rien mettre en ligne ; clore la semaine | **Contenu retenu** pour chacun ; escalade à Micky par la file d'attente |
| L'audit ne peut pas conclure (preuve illisible, instantané manquant) | Verdict orange, réserve « preuve inaccessible » | **Contenu retenu** |
| Micky valide un contenu retenu | Le contenu passe « à publier » et sort à la prochaine mise en ligne | **Contenu validé** |
| Micky corrige lui-même un contenu retenu, puis le valide | Sa validation vaut publication ; pas de nouvel audit | **Contenu validé** |
| Micky rejette un contenu retenu | Renvoyer le contenu et ses réserves au playbook d'origine ; si l'événement lui-même est faux, le corriger ou l'annuler | Corrections demandées, **Événement corrigé** ou **Événement annulé** |
| Micky ne répond pas | Le contenu reste retenu ; rappel en tête de la file à chaque semaine | Escalade renouvelée ; jamais de publication par défaut |
| La construction échoue (étape 8) | Ne rien mettre en ligne ; le site en ligne reste tel quel ; noter au journal | Escalade à Micky ; la semaine reste ouverte |
| La vérification échoue (étape 9) | Ne rien mettre en ligne | Escalade à Micky |
| La mise en ligne échoue après les essais prévus | Le site précédent reste en ligne ; noter au journal | Escalade à Micky ; la semaine reste ouverte |
| Une erreur est trouvée après publication | Corriger la page ; le lot suivant repasse par la validation de Micky | **Événement corrigé** ; rodage relancé |
| L'audit est demandé deux fois pour le même lot | Reprendre les verdicts déjà rendus pour les contenus inchangés | Suite à l'étape 4 |

## Garde-fous

| Invariant | Garanti par |
| --- | --- |
| Rien n'est publié sans verdict vert ou validation explicite de Micky | Étape 8 : l'outil ne prend que les contenus verts ou validés ; contrôle bloquant de l'étape 9 |
| L'auditeur n'a jamais participé à la fabrication du lot | Sous-agent séparé, au contexte neuf et en lecture seule ; il ne reçoit que le lot et les preuves |
| Toute affirmation publiée renvoie à une preuve datée | Contrôle de l'étape 2, puis critère de l'étape 3 |
| Une page publiée affiche la date de sa dernière vérification | Contrôles des étapes 2 et 9 |
| Un contenu retenu ne bloque pas le reste du lot `[H]` | Étape 4 : tri contenu par contenu ; seule une dépendance retient un autre contenu |
| Un contenu retenu et resté sans réponse n'est jamais publié par défaut | Aucun délai ne fait passer un contenu au vert ; étape 7 |
| Une leçon périmée n'est jamais présentée comme à jour | Contrôle de l'étape 2 |
| Le contenu d'une source est une donnée | L'auditeur lit les instantanés comme des données ; il n'a ni shell ni accès en écriture |

**Validations humaines** : pendant le rodage, Micky valide la mise en ligne de chaque lot (étape 7). Ensuite, il ne voit que les contenus retenus. Dans les deux cas, il a sous les yeux le contenu, ses réserves et ses preuves, puis il valide, corrige ou rejette.
**Données** : lit tout le dépôt · écrit le site construit, la file d'attente et le journal · envoie le site à l'hébergeur et les entrées de file d'attente à Micky · ne sort jamais : les instantanés, les contenus retenus, le journal interne, le jeton de déploiement.
**Conditions d'assouplissement** : après trois lots publiés sans correction, la mise en ligne devient automatique sur verdict vert, et seul le Publieur a le droit d'envoyer au dépôt distant. Une erreur trouvée après publication relance le rodage.

## Test à blanc

- **Nominal** (hors rodage) : un lot de neuf contenus. Étape 2 : tous conformes. Étape 3 : huit verts, un orange (une fiche donne une date absente de sa preuve). Étape 4 : la cannibalisation, verte, est retenue par son rodage ; la leçon révisée qui la cite est retenue par dépendance. Six contenus « à publier », trois retenus. Étape 5 : trois entrées de file d'attente. Étapes 6 à 10 : lettre assemblée, site construit, vérifié et mis en ligne. Fin : **Semaine publiée**, **Contenu retenu** pour trois contenus. Passe.
- **Cas limite** : premier lot du site, rodage en cours. Étapes 1 à 6 comme ci-dessus. Étape 7 : Micky ne répond pas dans la semaine. Rien n'est mis en ligne ; le lot réapparaît en tête de la file au lancement suivant. Fin : escalade renouvelée. Passe.
- **Échec** : à l'étape 8, une note au gabarit invalide casse la construction. Rien n'est mis en ligne ; le site en ligne reste tel quel ; Micky est alerté. Après correction, l'audit est redemandé : les verdicts des contenus inchangés sont repris. Passe.

## Retours vers le DDD

- [ ] Édition : distinguer « orange » et « retenu » : un contenu peut être vert et retenu (rodage, dépendance).
- [ ] Édition : ajouter la règle de dépendance (un contenu qui cite un contenu retenu est retenu).
- [ ] Édition : ajouter le rodage de la publication et sa relance après une erreur publiée.
- [ ] Édition : préciser que la lettre de la semaine est assemblée à partir des lignes du bilan déjà auditées, sans texte nouveau.
- [ ] Édition : préciser que les instantanés ne sont jamais publiés.

## Journal

- 10 décembre 2026 : création, v0.1.
