# `utils.client_telemetry_metrics`

<small>`utils/client_telemetry_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/client_telemetry_metrics.py)</small>

Process-local ingest signals. Durable aggregates remain the source of truth.

**`CLIENT_TELEMETRY_INGEST_TOTAL`** = `Counter('omi_client_telemetry_ingest_events_total', 'Complementary client-telemetry ingest outcomes. Accepted counters l`


## Functions

### `record_ingest(result: str) -> None`
