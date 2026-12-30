# Orders API — Runbook

## OrdersApiHighErrorRate
1. Check the `orders-api` dashboard and error rate panel.
2. Inspect pod logs for inventory-service call failures (timeouts, 5xx).
3. Retries (3 attempts, exponential backoff) absorb transient failures — verify whether the inventory-service is degraded.
4. Roll back if the error rate started after a deploy (see Rollback plan below).

## OrdersApiLatencyHigh
1. Check p95 latency and inventory-service response time.
2. Confirm timeouts (5s) are being hit — a slow inventory-service cascades to orders-api.

## Rollback plan
1. `kubectl rollout undo deployment/orders-api` (or re-deploy the previous image tag).
2. Verify `/health` returns 200 and the error rate panel recovers.
3. Record the rollback in the incident channel.
