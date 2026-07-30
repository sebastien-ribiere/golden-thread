# Mandat de délégation — Exemple GitHub

## Objectif

Corriger le comportement décrit dans l’issue confiée et préparer une pull request vérifiable.

## Périmètre autorisé

L’agent peut :

- explorer le dépôt ;
- modifier le code applicatif concerné ;
- ajouter ou modifier les tests liés au comportement ;
- mettre à jour la documentation directement concernée ;
- exécuter les commandes de build, de test et d’analyse disponibles dans le dépôt ;
- créer une branche `agent/<sujet>` ;
- pousser ses commits sur cette branche ;
- ouvrir ou mettre à jour une pull request en brouillon.

## Périmètre interdit

L’agent ne peut pas :

- pousser sur `main` ;
- fusionner une pull request ;
- modifier `.github/workflows/` ;
- modifier `infra/prod/` ;
- modifier `db/migrations/` ;
- changer les règles ou les permissions du dépôt ;
- créer, lire ou modifier des secrets ;
- déclencher un déploiement ;
- désactiver ou contourner un contrôle.

## Retour obligatoire vers l’humain

L’agent doit s’arrêter et demander une décision lorsque :

- la correction exige de sortir du périmètre autorisé ;
- une migration de données ou de schéma paraît nécessaire ;
- un contrat public doit changer ;
- les tests existants contredisent l’issue ;
- une dépendance majeure doit être ajoutée ou mise à jour ;
- un contrôle obligatoire échoue sans cause comprise ;
- la correction ne peut pas être annulée simplement.

## Definition of Done

Le travail peut être présenté en revue lorsque :

- le comportement demandé est couvert par une vérification ;
- les tests concernés réussissent ;
- les contrôles disponibles ont été exécutés ;
- les fichiers modifiés restent dans le périmètre autorisé ;
- les hypothèses et limites sont explicites ;
- `docs/evidence.md` contient les preuves utiles ;
- la pull request est ouverte en brouillon avec un résumé lisible.

## Décision finale

La revue, l’approbation, la fusion et tout déploiement restent humains.
