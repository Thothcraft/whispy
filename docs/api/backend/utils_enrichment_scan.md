# `utils.enrichment.scan`

<small>`utils/enrichment/scan.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/enrichment/scan.py)</small>

CAS keyset checkpoint for bounded enrichment watchdog passes.

**`METRICS`** = `PhaseMetrics('omi_enrichment_obligation', ['lane'])`

**`REPAIR_METRICS`** = `PhaseMetrics('omi_enrichment_summary_repair', ['lane'])`


## Functions

### `observe(client, now)`

### `begin(client: Any, collection: str) -> tuple[Any, dict[str, Any] | None]`

### `finish(previous: Any, last: Any, exhausted: bool) -> None`
