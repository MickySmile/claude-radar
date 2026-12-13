---
type: lecon
titre: "Async tools : Claude continue pendant qu'un outil travaille"
niveau: decouverte
offre_minimale: "non précisé"
perimee: false
publication: vert
verifie_le: 2026-12-12
---

# Async tools : Claude continue pendant qu'un outil travaille

## Liens
enseigne:: [[Async tools]]
prerequis:: aucun

## Le concept
Async tools est au stade disponible depuis le 9 décembre 2026 sur la Messages API de la Claude Platform, et en bêta dans Claude Managed Agents depuis la même date. Quand Claude appelle un outil lent, l'application n'a plus à le faire attendre : elle répond tout de suite par un bloc `tool_result` dont le `status` vaut `"running"`, puis envoie le vrai résultat quand il est prêt. Pendant ce temps, Claude continue son travail. Sur la Messages API, on déclare aussi un outil d'attente dans `tools` : Claude l'appelle quand il n'a plus rien d'autre à faire ou à dire avant l'arrivée d'un résultat. Dans Claude Managed Agents, on active la fonction en donnant à `async_tools` la valeur `{"type": "enabled"}` à la création d'une session. Les modèles compatibles se vérifient avec la valeur `capabilities.async_tools.supported` de la Models API ; les offres concernées ne sont pas précisées.

Sources : [Changelog | Claude by Anthropic](https://claude.com/changelog) et [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview), entrées du 2026-12-09, lues le 2026-12-12.

## Un exemple
L'assistant interne d'un service client demande à un outil maison un relevé de facturation qui prend plusieurs minutes à produire. L'application répond aussitôt que l'outil est en cours, Claude poursuit sa réponse au client, puis reçoit le relevé dès qu'il est prêt.

## À toi
Exercice de lecture, sans compte. À l'aide du concept ci-dessus :
1. Remets dans l'ordre ces quatre moments : (a) Claude continue son travail ; (b) l'application répond par un `tool_result` au `status` `"running"` ; (c) l'application envoie le résultat de l'outil ; (d) Claude appelle un outil lent.
2. Dans Claude Managed Agents, quel réglage active la fonction, et à quel moment ?
3. Sur quel produit la fonction est-elle disponible, et sur lequel est-elle en bêta ?

Résultat attendu : 1. d, b, a, c. 2. `async_tools` à `{"type": "enabled"}`, à la création d'une session. 3. Disponible sur la Messages API de la Claude Platform ; en bêta dans Claude Managed Agents. Les sources n'en disent pas plus.

Pour aller plus loin, il faut un accès à la Claude Platform ; l'offre minimale n'est pas précisée.

## À retenir
- Async tools est disponible sur la Messages API depuis le 9 décembre 2026, et en bêta dans Claude Managed Agents.
- L'application signale qu'un outil tourne encore (`"running"`), puis envoie son résultat plus tard.
- Pendant l'attente, Claude continue son travail.

## Sources
- [Changelog | Claude by Anthropic](https://claude.com/changelog) · lu le 2026-12-12
- [Claude Platform release notes - Claude Platform Docs](https://platform.claude.com/docs/en/release-notes/overview) · lu le 2026-12-12
