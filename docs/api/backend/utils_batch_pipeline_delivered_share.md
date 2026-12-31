# `utils.batch_pipeline.delivered_share`

<small>`utils/batch_pipeline/delivered_share.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/delivered_share.py)</small>

Per-route, per-language delivered share, sampled from bounded job metadata.

The 2026-11-13 Japanese miss was invisible because every batch signal was
either global or counted from the commit side. A provider unit that never
leaves ``vendor_held`` has no result row, so a commit-based ratio cannot see
it. This sample counts admissions instead, then asks whether each unit carries
the delivery stamp that ``ProjectionStore.acknowledge`` writes when the
transcript is published.

A recorded unit is *delivered in target* when the acknowledge happens within
``TARGET_SECONDS`` of admission. The share is per (route, language) cell, so a
language whose provider route stalls falls on its own row while the fleet-wide
number stays near normal.

Language labels are bounded to the codes the batch route tables can emit; any
code outside that vocabulary folds to ``other`` and an empty/undeclared
language folds to ``unknown``. Neither folded cell is alarmed, and the
``other`` volume is exported so a vocabulary gap stays visible.

Scrapes never read: one bounded metadata page per cohort, on the maintenance
leader, at most every ``SAMPLE_SECONDS``. A failed page removes the counts and
the ratio (never a synthetic zero) while the sample age keeps its last
successful value; the counts and ratio also expire in ``collect`` if
supervision stops.

**`PREFIX`** = `'omi_batch_pipeline_delivered_share_'`

**`SAMPLE_SECONDS`** = `300`

**`FRESH_SECONDS`** = `600`

**`OTHER`** = `'other'`

**`UNKNOWN`** = `'unknown'`

**`LANGUAGES`** = `frozenset({'af', 'ar', 'az', 'be', 'bg', 'bn', 'bs', 'ca', 'cs', 'cy', 'da', 'de', 'el', 'en', 'es', 'et', 'eu', 'fa', '`

**`BASELINE_FACTOR`** = `0.7`

**`MIN_VOLUME`** = `20`

**`METRICS`** = `{'ratio': 'Share of admitted units delivered within the target, per route and language', 'admitted_units': 'Units admitt`

**`SCAN_ONLY`** = `(Gauge('omi_batch_pipeline_delivered_share_ratio', METRICS['ratio'], ['route', 'language'], registry=None), Gauge('omi_b`


## class `DeliveredShare`

Leader-owned sampler; the metrics registry owns collection.

### `__init__(self, registry)`

### `describe(self)`

### `deactivate(self)`

### `refresh(self, store)`

### `collect(self)`

## Functions

### `enabled() -> bool`

### `route_of(job: dict) -> str`

The route the unit executed, else its admission route, else unknown.

### `language_of(job: dict) -> str`

### `cells(rows) -> dict[tuple[str, str], tuple[int, int]]`

(route, language) -> (admitted, delivered in target). Pure; no IO.

### `share(admitted: int, delivered: int) -> float | None`

### `alarm_cells(cells_by_key, baselines) -> list[tuple[str, str, float, float]]`

Cells that would fire the Grafana baseline rule. Mirrors its arithmetic.

``baselines`` carries each cell's trailing peak; a cell with no observed
baseline, folded language or too little volume cannot fire.
