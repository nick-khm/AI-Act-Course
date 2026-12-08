---
license: mit
language:
- en
datasets:
- iris
metrics:
- accuracy
- f1
pipeline_tag: tabular-classification
---

# Iris Random Forest Classifier

## Model Details

- Model name: Iris Classifier
- Author: Nikita Kharaim
- Date: 2026-12-08
- Version: iris-v1
- Model type: Random Forest Classifier
- Framework: Scikit-learn
- Number of estimators: 10
- Random state: 42
- License: MIT

## Intended Use

This model is designed to classify iris flowers into three species: Setosa, Versicolor and Virginica, based on four morphological measurements.

It is intended for educational purposes and experimentation with machine learning classification.

It is not intended for classifying other plant species or for critical decision-making.

## Factors (Facteurs)

The model uses four numerical features:

- Sepal length
- Sepal width
- Petal length
- Petal width

All measurements are expressed in centimeters.

Model performance may be affected by measurement errors, missing values and changes in feature distributions.

The original dataset is balanced, with 50 observations per species.

## Metrics (Métriques)

The following metrics are used to evaluate the model:

- Accuracy: 1.00
- Macro precision: 1.00
- Macro recall: 1.00
- Macro F1-score: 1.00

## Training Data (Données d'entraînement)

- Dataset: Iris dataset provided by Scikit-learn
- Total dataset size: 150 observations
- Training set size: 120 observations (80%)
- Number of features: 4
- Number of classes: 3
- Random state: 42

## Evaluation Data (Données d'évaluation)

The model was evaluated on a separate test set containing 30 observations (20% of the original dataset).

The test data was not used during training.

Class distribution:

- Setosa: 10 observations
- Versicolor: 9 observations
- Virginica: 11 observations

## Quantitative Analyses (Analyses quantitatives)

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Setosa | 1.00 | 1.00 | 1.00 | 10 |
| Versicolor | 1.00 | 1.00 | 1.00 | 9 |
| Virginica | 1.00 | 1.00 | 1.00 | 11 |
| Macro average | 1.00 | 1.00 | 1.00 | 30 |
| Weighted average | 1.00 | 1.00 | 1.00 | 30 |

Overall accuracy: 100%.

## Ethical Considerations (Considérations éthiques)

The dataset contains botanical measurements and does not contain personal or sensitive human data.

No significant human discrimination risks have been identified for the intended educational use.

The model should not be used outside its intended scope without additional validation.

## Caveats and Recommendations (Limites et recommandations)

- The dataset is relatively small.
- The model only supports three iris species.
- Perfect accuracy on 30 test observations does not guarantee perfect performance on unseen real-world data.
- Additional evaluation and cross-validation are recommended before production deployment.
- Serialized pickle files should only be loaded from trusted sources.

## Reproductibility

- Training script: train.py
- Algorithm: RandomForestClassifier
- Number of estimators: 100
- Random state: 42
- Test size: 0.2
- Git commit SHA: 4ef6ca7160d2c4693f037959bee2527f8ead353c
- MLflow run ID: bf7e157f8f6f41f598aca64ffbadce48
- Dataset hash: N/A
- Model artifact: models/iris_classifier.pkl

Training commands:

    uv sync
    uv run train.py

## Audit & Monitoring

Successful predictions are recorded in structured
audit logs and correlated using a unique request ID.

Inference latency is recorded for each prediction.

Automated drift monitoring is not implemented.

See [Audit Trail](./audit_trail_README.md).

## AI Act Risk Classification

See [Risk Classification](./risk_classification.md).
