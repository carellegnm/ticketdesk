# Pipeline TicketDesk

## Schéma
```
Développeur
   | git push
   v
Dépôt GitHub (ticketdesk)
   | déclenche
   v
GitHub Actions : code -> Python 3.13 -> tests
   |-- échec  : croix rouge, corriger et repousser
   |-- succès : coche verte (déploiement plus tard)
```

## État de l'automatisation
| Étape | Automatisée ? | Outil / séance |
|---|---|---|
| Commit et push | Non (manuel) | Git, S01 |
| Lint | Non | Linters Python/YAML, S03 et S06 |
| Tests unitaires | Oui (push sur main, PR) | GitHub Actions, S01 |
| Build d'image | Non | Docker, S04 à S06 |
| Scan de sécurité | Non | Dépendances, image, secrets, S08 |
| Déploiement | Non | Déploiement et rollback, S07 |
| Supervision | Non | Journaux, métriques, alertes, S09 |
