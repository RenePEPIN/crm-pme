# Sprint

## Cadence
- Granularité stricte: 15 a 30 minutes par étape.
- TDD incrémental: 1 comportement = 1 test = 1 implémentation = 1 review.

## Ordre d’exécution (obligatoire)
1. Analyse du comportement ciblé.
2. Test rouge écrit par IA.
3. Implémentation minimale par utilisateur.
4. Test vert.
5. Review IA.
6. Refactor contrôlé.
7. Capitalisation init-saas.

## Sprint 0 - Mise en place du cadre
1. Valider périmètre MVP CRM PME.
2. Définir premier comportement métier atomique.
3. Préparer structure module cible.
4. Ecrire le premier test commenté.

## Critères de validation
- Tous les docs ISDF présents et à jour.
- Aucun saut d’étape pipeline.
- Test du comportement ciblé explicite et justifié.
- Liste des fichiers a créer/modifier/ne pas toucher publiée avant implémentation.

## Politique de mise à jour incrémentale
- Ne jamais réécrire complètement ce document.
- Toute évolution de sprint est ajoutée sous forme d’entrée datée.
- Toute entrée mentionne: AJOUTER, MODIFIER, DEPRECIER.

## Fin de sprint obligatoire
Pour chaque sprint clôturé, produire:
1. Analyse du sprint
2. Analyse du code
3. Analyse de l’architecture
4. Analyse des tests
5. Analyse des risques
6. Dette technique
7. Recommandations

## Rapport de fin de sprint (template)
- REALISE
- EN COURS
- A FAIRE
- RISQUES
- DETTE TECHNIQUE
- EVOLUTION INIT-SAAS
- SCORE QUALITE
- PROCHAIN SPRINT

## Journal des évolutions sprint

### 2026-06-11 - Sprint 0
- AJOUTER: Cadence, ordre d’exécution, critères de validation.
- AJOUTER: Bloc de fin de sprint obligatoire et template de rapport.
- MODIFIER: Aucune section modifiée à ce stade.
- DEPRECIER: Aucune section dépréciée à ce stade.

## Sprint 1 - Comportement 1 (démarrage)

### Objectif atomique
- Créer un client avec un email valide.

### Séquence TDD de cet incrément
1. Test rouge: création client valide.
2. Implémentation minimale par utilisateur.
3. Test vert.
4. Review IA.
5. Refactor ciblé.

### Fichiers de travail (Sprint 1 - comportement 1)
- À créer: `backend/app/modules/customers/tests/test_create_customer.py`
- À modifier (implémentation utilisateur): `backend/app/modules/customers/service.py`
- À ne pas modifier: `backend/app/main.py`, `backend/app/core/security.py`, `backend/app/core/settings.py`

## Journal des évolutions sprint

### 2026-06-11 - Sprint 1
- AJOUTER: Démarrage du Sprint 1 et premier comportement métier atomique.
- MODIFIER: Aucune section modifiée à ce stade.
- DEPRECIER: Aucune section dépréciée à ce stade.

## Roadmap de construction - 2026-06-12

### Étape 1 - Fondations
Pourquoi maintenant : sans cadre documentaire, séparation des responsabilités et stratégie de test, tout le reste dérive rapidement.

### Étape 2 - Création client valide
Pourquoi maintenant : il faut un chemin nominal minimal avant d'ajouter les refus métier et les opérations avancées.

### Étape 3 - Refus des emails invalides
Pourquoi maintenant : une fois le chemin nominal posé, on verrouille immédiatement la qualité des données entrantes.

### Étape 4 - Refus des doublons email
Pourquoi maintenant : après la validité syntaxique, il faut protéger l'unicité métier de la base client.

### Étape 5 - Consultation et listing client
Pourquoi maintenant : les données créées doivent pouvoir être relues avant d'autoriser des opérations plus risquées.

### Étape 6 - Modification client
Pourquoi maintenant : modifier un client n'a de sens qu'une fois la création et la consultation stables.

### Étape 7 - Suppression ou archivage client
Pourquoi maintenant : c'est une opération destructive qui doit arriver après la lecture et la modification sécurisées.

### Étape 8 - Recherche et filtrage client
Pourquoi maintenant : la recherche devient utile quand plusieurs enregistrements fiables existent déjà.

### Étape 9 - Authentification et RBAC appliqués au flux client
Pourquoi maintenant : le squelette existe déjà, mais l'application fine des permissions doit suivre des cas métier concrets.

## Position actuelle - 2026-06-12

ROADMAP

- [✔] Analyse
- [✔] Architecture
- [✔] Setup
- [✔] Création client valide
- [➡] Refus des emails invalides
- [ ] Refus des doublons email
- [ ] Consultation client
- [ ] Modification client
- [ ] Suppression ou archivage client
- [ ] Recherche client
- [ ] Auth + RBAC sur opérations client

## Definition of Done - Fonctionnalité
- [ ] Tests validés
- [ ] Review effectuée
- [ ] Documentation mise à jour
- [ ] Changelog mis à jour
- [ ] Dette technique identifiée
- [ ] Progression documentée
- [ ] Capitalisation init-saas réalisée

Une fonctionnalité reste en cours tant que tous les points ne sont pas validés.

## Analyse de fin de sprint - Addendum A
À la clôture d'un sprint, produire systématiquement :
1. Analyse fonctionnelle
2. Analyse technique
3. Analyse architecturale
4. Analyse des tests
5. Analyse de la dette technique
6. Analyse des risques
7. Analyse pédagogique

## Suivi de progression senior - Addendum A
À la clôture d'un sprint, évaluer et justifier :
- autonomie
- qualité du code
- compréhension métier
- architecture
- capacité de débogage
- capacité de refactorisation

Puis attribuer un niveau : Junior, Junior+, Intermédiaire, Intermédiaire+, Senior Junior, Senior ou Senior+.

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Roadmap de construction - 2026-06-12`, `Position actuelle - 2026-06-12`, `Definition of Done - Fonctionnalité`, `Analyse de fin de sprint - Addendum A`, `Suivi de progression senior - Addendum A`.
- SECTION À MODIFIER: Interprétation opérationnelle du Sprint 1 rectifiée via la nouvelle position actuelle.
- SECTION À DÉPRÉCIER: Aucune.

## Journal des évolutions sprint

### 2026-06-12 - Sprint 1
- AJOUTER: Roadmap de construction détaillée et position actuelle lisible.
- AJOUTER: Definition of Done pour clôturer une fonctionnalité.
- AJOUTER: Exigences d'analyse de fin de sprint et d'évaluation de progression senior.
- MODIFIER: Statut opérationnel du Sprint 1 clarifié en indiquant que la création client valide est terminée et que le prochain incrément vise le refus d'email invalide.
- DEPRECIER: Aucune section dépréciée à ce stade.

## Réinitialisation du Sprint 1 - 2026-06-12

### Décision
Le test de création client valide et l'implémentation `service.py` du module `customers` sont retirés pour redémarrer le Sprint 1 depuis le début.

### Impact immédiat
- Le comportement 1 n'est plus considéré comme implémenté.
- Le prochain livrable redevient : analyse du comportement 1 puis nouveau test rouge.
- La roadmap reste inchangée, mais la position actuelle revient au démarrage de la création client.

## Position actuelle - Réinitialisée au 2026-06-12

ROADMAP

- [✔] Analyse
- [✔] Architecture
- [✔] Setup
- [➡] Création client valide
- [ ] Refus des emails invalides
- [ ] Refus des doublons email
- [ ] Consultation client
- [ ] Modification client
- [ ] Suppression ou archivage client
- [ ] Recherche client
- [ ] Auth + RBAC sur opérations client

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Réinitialisation du Sprint 1 - 2026-06-12` et `Position actuelle - Réinitialisée au 2026-06-12`.
- SECTION À MODIFIER: La position actuelle revient au démarrage du comportement de création client.
- SECTION À DÉPRÉCIER: L'interprétation précédente qui considérait le comportement 1 comme implémenté et validé.

## Journal des évolutions sprint

### 2026-06-12 - Sprint 1 - Réinitialisation
- AJOUTER: Décision de retrait du test et de l'implémentation `customers/service.py`.
- MODIFIER: Position actuelle ramenée au début du comportement "création client valide".
- DEPRECIER: Le statut précédent présentant le comportement 1 comme terminé.

## Analyse de redémarrage - Sprint 1 / Comportement 1 - 2026-06-12

### Problème métier visé
Une PME doit pouvoir enregistrer un client avec les informations minimales nécessaires pour démarrer la relation commerciale.

### Comportement ciblé maintenant
Créer un client avec un nom et un email valide, puis obtenir en retour une représentation exploitable de ce client.

### Pourquoi ce comportement arrive maintenant
Il ouvre le premier chemin nominal du module clients. Sans lui, les cas d'erreur à venir ne seraient pas interprétables, car le système n'aurait aucun comportement valide de référence.

### Ce que ce comportement débloque ensuite
- le refus d'un email invalide
- le refus d'un doublon email
- la consultation d'un client créé
- l'exposition future via une route API

### Risque protégé
Éviter un module clients vide ou ambigu, incapable d'exprimer clairement son contrat minimal.

### Hypothèse de travail
Si aucun service `create_customer` n'existe encore, le nouveau test rouge échouera immédiatement sur l'absence du module ou de la fonction attendue, ce qui confirmera que le sprint redémarre bien depuis la phase rouge.

### Vérification discriminante
Exécuter uniquement le test `test_create_customer_with_valid_email_returns_customer_payload` avec `pytest` dans `backend/`.

### Fichiers de travail révisés
- À créer: `backend/app/modules/customers/service.py`
- À créer: `backend/app/modules/customers/tests/test_create_customer.py`
- À ne pas modifier: `backend/app/main.py`, `backend/app/core/security.py`, `backend/app/core/settings.py`

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Analyse de redémarrage - Sprint 1 / Comportement 1 - 2026-06-12`.
- SECTION À MODIFIER: Les fichiers de travail du comportement 1 sont révisés pour refléter un vrai redémarrage sans `service.py` existant.
- SECTION À DÉPRÉCIER: La variante précédente qui présentait `service.py` comme simple fichier à modifier.

## Journal des évolutions sprint

### 2026-06-12 - Sprint 1 - Reprise
- AJOUTER: Analyse de redémarrage du comportement 1.
- MODIFIER: Les fichiers de travail du comportement 1 sont réalignés avec un redémarrage depuis zéro.
- DEPRECIER: L'ancienne hypothèse de reprise avec `service.py` déjà présent.
