# demo-orders-api

Synthetic demo service used to showcase the SRE Standards commit-time gap report.

## Architecture

```
client ──► orders-api (Flask) ──► inventory-service (external)
                  │
                  ├── /health     liveness/readiness
                  ├── /metrics    Prometheus text endpoint
                  └── /api/orders order create / read
```

This service is intentionally mid-maturity: it has a Dockerfile, health and metrics
endpoints, and an architecture doc, but is missing timeouts, tests, and operational
documentation.
