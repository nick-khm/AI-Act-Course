# Audit Trail — Iris Classification API

## Champs loggés et justification

| Champ | Justification |
|---|---|
| `request_id` | Identification unique et corrélation des requêtes. |
| `timestamp` | Reconstitution de la chronologie des événements. |
| `model_version` | Identification de la version du modèle utilisée. |
| `mlflow_run_id` | Traçabilité du pipeline d'entraînement. |
| `git_sha` | Référence au code source (valeur fictive dans cet exercice). |
| `input_hash` | Vérification de l'intégrité des données d'entrée. |
| `prediction` | Résultat de la prédiction. |
| `confidence` | Score de confiance fourni par le modèle. |
| `latency_ms` | Suivi des performances d'inférence. |
| `user_id_pseudo` | Identification pseudonymisée de l'utilisateur. |

Les données d'entrée et les identifiants utilisateurs bruts ne sont pas conservés dans les logs afin de respecter le principe de minimisation des données.

## Base légale (RGPD)

Dans un contexte de production, la collecte des logs peut être justifiée par :

- L'intérêt légitime du responsable du traitement, conformément à l'article 6.1.f du RGPD, sous réserve d'une mise en balance des intérêts.
- Une obligation légale, conformément à l'article 6.1.c du RGPD, lorsqu'elle est applicable.
- L'article 12 de l'AI Act, qui prévoit des capacités de journalisation pour les systèmes d'IA à haut risque.

Le présent projet est un démonstrateur pédagogique de classification de fleurs, et non un système à haut risque.

## Durée de conservation

L'article 19 de l'AI Act prévoit une durée minimale de conservation de six mois pour les logs concernés des systèmes à haut risque, sauf disposition légale contraire applicable.

Pour ce projet, une durée de conservation de six mois est retenue à titre pédagogique.

La suppression automatique des logs expirés reste à implémenter.

## Protection des données

Les identifiants utilisateurs sont pseudonymisés avec HMAC-SHA256 et une clé secrète stockée dans une variable d'environnement.

Les données d'entrée sont représentées par une empreinte SHA-256.

Contrairement à l'anonymisation, la pseudonymisation permet de conserver un lien indirect avec un utilisateur. Les données pseudonymisées restent donc soumises au RGPD lorsqu'elles constituent des données personnelles.

La clé secrète ne doit jamais être publiée dans le repository Git.

## Droits des utilisateurs

Dans un environnement de production, les utilisateurs doivent pouvoir exercer leurs droits d'accès, de rectification et d'effacement, sous réserve des conditions et obligations légales applicables.

Le script `src/audit_query.py` permet de retrouver une prédiction à partir de son `request_id`.

Un mécanisme de vérification de l'identité, de traitement des demandes et de suppression des données devra être implémenté avant une utilisation réelle en production

## Log storage and retrieval

Audit logs are stored in `logs/audit.jsonl`.

Docker Compose persists logs using a bind mount.

To retrieve a prediction, run from the project root:

```bash
uv run src/audit_query.py --request_id REQUEST_ID
```

## Technical limitations

- Local file storage
- No automatic log rotation or retention
- No centralized monitoring
- No dedicated audit logging of failed predictions

## Related documentation

- [Model Card](./model_card.md)
- [Risk Classification](./risk_classification.md).
