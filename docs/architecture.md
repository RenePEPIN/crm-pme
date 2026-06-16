# Architecture

## Vision globale
Ce projet applique ISDF v4.2 en mode CTO strict: séparation claire entre pilotage, tests, implémentation et review.

Objectif initial: construire un CRM PME modulaire (FastAPI + Next.js) avec progression incrémentale orientée comportements métier.

## Core vs Modules
- Core (`backend/app/core/`): sécurité, permissions, configuration, utilitaires transverses.
- API (`backend/app/api/`): endpoints et orchestration HTTP, sans logique métier lourde.
- Modules métier (à créer sous `backend/app/modules/`): clients, opportunités, activités, facturation, etc.
- Frontend (`frontend/app/`): UI, workflows utilisateurs, validation de saisie côté client.

## Flux système
1. Requête frontend -> API FastAPI.
2. API délègue au service métier du module.
3. Service applique règles métier et permissions.
4. Persistance (à structurer dans module infra/DB dédié).
5. Réponse API standardisée -> rendu frontend.

## Responsabilités
- `main.py`: bootstrap et orchestration uniquement.
- `app/api/*`: transport, validation d’entrée/sortie, mapping erreurs.
- `app/core/*`: politiques transverses, sécurité, réglages.
- `app/modules/*`: comportements métier atomiques, testables.

## Contraintes d’architecture
- Une règle métier = une responsabilité = un test dédié.
- Pas de logique métier dans les routes.
- Couplage faible entre modules.
- Conventions de nommage explicites orientées domaine.

## Gouvernance de traçabilité documentaire
- Interdiction d’écrasement: toute évolution est ajoutée en fin de document.
- Toute modification doit être classée dans l’une des catégories: AJOUTER, MODIFIER, DEPRECIER.
- Les stratégies anciennes restent consultables avec un statut déprécié.

## Journal des évolutions architecture

### 2026-06-11 - Sprint 0
- AJOUTER: Cadre d’architecture initial Core/API/Modules/Frontend.
- AJOUTER: Contraintes SOC et testabilité.
- MODIFIER: Aucune section modifiée à ce stade.
- DEPRECIER: Aucune section dépréciée à ce stade.

## Project Walkthrough - 2026-06-12

### Vision du produit
Le produit cible est un CRM PME simple, modulaire et traçable. Il aide une petite ou moyenne entreprise à centraliser ses clients, sécuriser ses opérations et structurer son cycle commercial sans dépendre d'outils dispersés.

Les utilisateurs principaux sont :
- le dirigeant ou responsable commercial
- les commerciaux
- les profils support ou administration

Les bénéfices attendus sont :
- une vue claire des clients
- des opérations homogènes et sécurisées
- un socle réutilisable pour init-saas

Quand le produit sera terminé, un utilisateur pourra se connecter, gérer ses clients de bout en bout, filtrer ses données, appliquer des permissions, puis étendre le CRM avec d'autres modules métier sans casser l'existant.

### Parcours utilisateur cible
1. L'utilisateur se connecte à l'application.
2. Il crée un client avec des données valides.
3. Il consulte la liste de ses clients.
4. Il ouvre une fiche client pour vérifier ses informations.
5. Il modifie ce client.
6. Il recherche un client par nom ou email.
7. Il supprime ou archive un client selon son niveau de permission.

### Vision de construction
- Le frontend Next.js affiche les écrans et guide les actions utilisateur.
- L'API FastAPI reçoit les requêtes, valide les entrées HTTP et retourne des réponses propres.
- Le dossier `core` gère les règles transverses comme sécurité, permissions et configuration.
- Les modules métier, comme `customers`, contiennent les comportements testables du domaine.
- La persistance sera ajoutée comme couche dédiée pour stocker durablement les données sans mélanger cette responsabilité avec l'API.

Interaction simple : l'utilisateur agit dans le frontend, le frontend appelle l'API, l'API délègue au module métier, puis le module applique les règles et renvoie un résultat contrôlé.

### Position architecturelle actuelle
Le projet dispose déjà des fondations de séparation des responsabilités et d'un premier comportement métier implémenté côté module clients. La prochaine phase consiste à enrichir ce module de validations et de consultations avant d'étendre le reste du CRM.

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Project Walkthrough - 2026-06-12`.
- SECTION À MODIFIER: Aucune section existante modifiée; le cadrage est ajouté en complément.
- SECTION À DÉPRÉCIER: Aucune.

## Journal des évolutions architecture

### 2026-06-12 - Sprint 1
- AJOUTER: Project Walkthrough produit, parcours utilisateur et vision de construction.
- AJOUTER: Position architecturelle actuelle pour situer le projet.
- MODIFIER: Aucune section existante modifiée; ajout complémentaire uniquement.
- DEPRECIER: Aucune section dépréciée à ce stade.
