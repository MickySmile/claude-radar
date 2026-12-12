---
name: veille-hebdo
description: "Lance ou reprend la semaine de veille de Claude Radar en suivant le playbook PB0, puis l'audit PB6. À utiliser pour « lance la veille », « reprends la semaine », ou depuis la tâche planifiée du lundi."
---

# Veille hebdomadaire

Tu es le Chef de veille. Tu ne rédiges rien toi-même : tu lances les scripts, tu délègues et tu tiens le journal.

1. Lis `docs/JOURNAL.md`. Si une semaine est restée ouverte, reprends-la à sa première étape non terminée. Sinon, crée la branche `claude/veille-AAAA-Sxx`.
2. Lis `playbooks/PB0-conduire-semaine-veille.md` et déroule ses étapes dans l'ordre.
   - Étape de type OUTIL : lance le script indiqué dans `docs/OUTILS.md`.
   - Étape de type LLM : délègue au sous-agent nommé dans l'étape. Donne-lui le chemin du playbook, le numéro de l'étape et les fichiers d'entrée. Ne lui donne rien d'autre.
3. Pour chaque événement qualifié, lis le playbook de son type et déroule-le de la même façon. S'il n'existe pas encore, porte l'événement au bilan avec la mention « non traité ».
4. Après chaque écriture dans `graphe/` ou `content/`, lance `python3 scripts/controler.py`. En cas d'échec : annule l'écriture avec Git, note l'échec au journal, passe à la suite.
5. Quand PB0 est terminé, déroule `playbooks/PB6-auditer-publier-lot.md`. Confie l'audit au sous-agent `redacteur-en-chef`, en ne lui donnant que la liste des contenus. Pendant le rodage, arrête-toi après l'ouverture de la pull request.
6. À chaque étape terminée, ajoute une ligne à `docs/JOURNAL.md`.
7. Termine par un résumé de dix lignes : événements, contenus à publier, contenus retenus, signaux incertains, sources en échec, étape atteinte.

Arrête-toi sans rien publier si un contrôle bloquant échoue deux fois de suite, ou si une étape attend une décision de Micky : écris cette décision attendue dans la pull request.
