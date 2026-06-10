# Regle de Capitalisation Projet crm-pme

Objectif obligatoire:
Transformer les recodages repetes en actifs du generateur init-saas.

## Boucle standard a appliquer sur chaque projet

1. Construire le projet avec init-saas.
2. Noter tout code recode manuellement.
3. Classer chaque recodage:
   - specifique client
   - repetable
4. Ajouter les elements repetables dans .init-saas/reuse_register.csv.
5. Evaluer la promotion en module/template via les criteres ci-dessous.
6. Apres validation, integrer dans init-saas avec tests de non-regression.

## Criteres de promotion en module/template

Un recodage est promu si:
- il apparait dans au moins 2 projets,
- le gain est mesurable (temps, qualite, reduction de risque),
- il ne casse pas le socle existant.

## Definition de fini (Done)

Un projet n'est pas considere termine tant que:
- le registre de reutilisation est complete,
- la decision de promotion (oui/non) est explicitee pour chaque recodage,
- les actions de capitalisation sont planifiees.