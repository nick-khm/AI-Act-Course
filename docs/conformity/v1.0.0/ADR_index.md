# Architecture Decision Records

## ADR-001 — FastAPI for model serving

### Decision

Use FastAPI to expose the inference endpoint.

### Motivation

- Python ecosystem integration
- Pydantic input validation
- Automatic OpenAPI documentation

### Alternatives

Flask, Django REST Framework.

### Consequences

Simple API implementation and automatic documentation.


## ADR-002 — MLflow for experiment tracking

### Decision

Use MLflow with a local SQLite backend.

### Motivation

- Track training runs
- Record hyperparameters and metrics
- Associate predictions with training metadata

### Alternatives

Manual tracking, Weights & Biases.

### Consequences

Improved experiment traceability.
Model artifacts remain stored locally.


## ADR-003 — JSONL audit log storage

### Decision

Store structured audit logs in a local JSONL file.

### Motivation

- Simple implementation
- Human-readable logs
- Easy integration with log collectors

### Alternatives

PostgreSQL, OpenSearch, Grafana Loki.

### Consequences

Suitable for local development.
Limited scalability and no automatic retention.


## ADR-004 — HMAC-SHA256 pseudonymization

### Decision

Pseudonymize user identifiers using HMAC-SHA256.

### Motivation

- Avoid storing raw user identifiers
- Correlate requests from the same user
- Protect identifiers using a secret key

### Alternatives

Plain SHA-256, random identifiers.

### Consequences

Requires secure key storage and management.


## ADR-005 — Docker Compose deployment

### Decision

Package and deploy the API using Docker Compose.

### Motivation

- Environment isolation
- Reproducible local deployment
- Persistent audit logs through bind mounts

### Alternatives

Native Python execution, Kubernetes.

### Consequences

Simple local deployment without orchestration overhead.
