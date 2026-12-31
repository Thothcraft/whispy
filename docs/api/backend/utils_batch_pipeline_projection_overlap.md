# `utils.batch_pipeline.projection_overlap`

<small>`utils/batch_pipeline/projection_overlap.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_overlap.py)</small>

Bounded, identifier-free sketches of already-read follow-up discovery pages.

No database IO or discovery decisions. A sketch is per scrape target, not an
exact process/row census. Epochs are encoded in register values so multiprocess
max aggregation cannot mix an old parity slot into a newer window.

**`WINDOW_SECONDS`** = `600`

**`REGISTERS`** = `64`

**`NAMESPACES`** = `frozenset({'batch_pipeline_dev', 'batch_pipeline_prod'})`

**`MODES`** = `frozenset({'legacy', 'due'})`

**`PREFIX`** = `'omi_batch_pipeline_projection_overlap'`


## class `OverlapObserver`

### `__init__(self, *, registry = REGISTRY, clock = time.time)`

### `observe(self, namespace: str, rows: list[str], mode: str) -> None`

## Functions

### `estimate(registers) -> float`

HLL64 estimate (nominal relative standard error 13%, not a hard bound).

### `decode(values, epoch: int) -> list[int]`

Reject partial/stale/reused-slot sketches rather than mixing epochs.

### `observe_page(namespace: str, rows: list[str], mode: str) -> None`

Telemetry failure cannot change discovery results/cursors or raise into the drain.

### `observer_for_store(store)`

Observe direct Firestore or its known mirror-only wrapper; exclude index/PG discovery.
