# Decisions

## D-001: Architecture modulaire backend
- Choix: organiser la logique métier dans `backend/app/modules/`.
- Alternatives: logique directe dans `api/`.
- Compromis: un peu plus de structure initiale, mais meilleure maintenabilité.

## D-002: TDD incrémental strict
- Choix: avancer comportement par comportement.
- Alternatives: specs larges puis implémentation globale.
- Compromis: progression plus lente au départ, risque de régression réduit.

## D-003: Rôle IA vs Utilisateur
- Choix: IA écrit tests/review, utilisateur écrit implémentation.
- Alternatives: IA code directement les modules.
- Compromis: plus d’échanges, meilleure montée en compétence et maîtrise architecture.

## D-004: SOC prioritaire
- Choix: `main.py` minimal, routes fines, services métiers isolés.
- Alternatives: orchestration centralisée dans un seul fichier.
- Compromis: plus de fichiers, lisibilité et testabilité supérieures.

## D-005: Traçabilité continue sans écrasement
- Choix: interdiction d’écrasement documentaire, mises à jour incrémentales uniquement.
- Alternatives: remplacement complet des documents à chaque sprint.
- Compromis: volume documentaire plus élevé, mais historique intégral préservé.

## D-006: Triple classification des mises à jour
- Choix: imposer AJOUTER, MODIFIER, DEPRECIER à chaque évolution documentaire.
- Alternatives: changelog libre non structuré.
- Compromis: discipline rédactionnelle plus stricte, auditabilité renforcée.

## Journal des évolutions décisions

### 2026-06-11 - Sprint 0
- AJOUTER: D-005 et D-006 pour gouvernance documentaire.
- MODIFIER: Aucune section modifiée à ce stade.
- DEPRECIER: Aucune section dépréciée à ce stade.

## D-007: Project Walkthrough obligatoire avant les étapes structurantes
- Choix: imposer un walkthrough projet avant le premier sprint, une fonctionnalité majeure ou un changement d'architecture.
- Alternatives: laisser le contexte global implicite dans les documents existants.
- Compromis: plus de discipline documentaire, mais meilleure compréhension du système pour l'utilisateur.

## D-008: Position actuelle et DoD visibles dans le pilotage
- Choix: afficher explicitement la roadmap courante, la position actuelle et une Definition of Done de fonctionnalité.
- Alternatives: suivre l'état uniquement via backlog et changelog.
- Compromis: plus de redondance documentaire, mais trajectoire plus lisible et audit plus rapide.

## Journal des évolutions décisions

### 2026-06-12 - Sprint 1
- AJOUTER: D-007 sur le walkthrough obligatoire.
- AJOUTER: D-008 sur la visibilité de la roadmap et de la Definition of Done.
- MODIFIER: Aucune section existante modifiée.
- DEPRECIER: Aucune section dépréciée à ce stade.
