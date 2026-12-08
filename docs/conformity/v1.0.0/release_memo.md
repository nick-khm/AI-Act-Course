# Release Memo — Iris Classification API

## Release information

- Version: v1.0.0
- Model version: iris-v1
- Date: 2026-12-08
- Maintainer: Nikita Kharaim

## Changes introduced

- Random Forest classification model
- MLflow experiment tracking
- FastAPI inference endpoint
- Docker Compose deployment
- Structured audit logs
- HMAC-based user pseudonymization
- Prediction audit query CLI
- Versioned conformity documentation

## Model performance

- Test accuracy: 1.0
- Test dataset: 30 samples
- Observed inference latency: 19 ms (single request)

See [Model Card](./model_card.md).

## Improvements

- Prediction traceability
- Training metadata tracking
- Structured documentation
- Data minimization

## Limitations and regressions

- Small evaluation dataset
- No comprehensive regression testing
- Local model artifact storage
- Local audit log storage
- Placeholder Git SHA
- No automated log retention
- No drift monitoring

## Technical validation

- Model training: passed
- MLflow tracking: passed
- Docker deployment: passed
- Sample prediction: passed
- Audit log generation: passed
- Audit query: passed

## Release decision

Approved for local educational deployment only.

Production deployment requires additional validation,
security controls and operational monitoring.
