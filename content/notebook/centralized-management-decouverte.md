---
type: lecon
titre: "Centralized management : une clé pour toutes les organisations"
niveau: decouverte
offre_minimale: Enterprise
perimee: false
publication: retenu
verifie_le: 2026-12-12
---

# Centralized management : une clé pour toutes les organisations

## Liens
enseigne:: [[Centralized management]]
prerequis:: aucun

## Le concept
Une entreprise peut avoir plusieurs organisations Claude. Centralized management les rassemble sous une organisation parente ; la fonction est au stade disponible depuis le 8 décembre 2026. Quand l'organisation parente est inscrite et compte une organisation Claude Enterprise, on peut créer sur admin.claude.com des clés Admin API qui valent pour toutes ses organisations. L'entreprise peut aussi relier plus d'un fournisseur d'identité, le service qui gère les connexions de ses salariés.

Sources : [Changelog | Claude by Anthropic](https://claude.com/changelog) et [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview), entrées du 2026-12-08, lues le 2026-12-12.

## Un exemple
Un groupe a deux filiales, chacune avec son organisation, dont une sur Claude Enterprise. L'équipe informatique crée une seule clé Admin API sur admin.claude.com pour automatiser ses tâches d'administration dans les deux organisations, au lieu de gérer une clé par filiale.

## À toi
Exercice de lecture, sans droit d'administrateur. Pour chacune de ces trois clés Admin API, dis si elle couvre une seule organisation ou toutes celles de l'organisation parente :
1. une clé créée hier sur admin.claude.com, l'organisation parente étant inscrite et comptant une organisation Claude Enterprise ;
2. une clé créée hier dans la Claude Console ;
3. une clé créée depuis claude.ai avant le 8 décembre 2026.

Résultat attendu : la clé 1 couvre toutes les organisations ; la clé 2 n'en couvre qu'une ; la clé 3 garde les accès qu'elle avait déjà, sans en gagner de nouveaux.

Pour aller plus loin sur ton propre compte, il faut une offre Enterprise ; les droits nécessaires pour inscrire l'organisation parente ou créer ces clés ne sont pas précisés.

## À retenir
- Centralized management est disponible depuis le 8 décembre 2026.
- Une clé Admin API créée sur admin.claude.com vaut pour toutes les organisations de l'organisation parente ; une nouvelle clé créée ailleurs n'en couvre qu'une.
- Une entreprise peut relier plusieurs fournisseurs d'identité.
