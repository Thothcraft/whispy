# `utils.observability.batch_census`

<small>`utils/observability/batch_census.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/batch_census.py)</small>

Census gauges: one exact count and one oldest-age reading per registered stock.

Series are created only when a process publishes a sample. A replica that never
ran the exporter exports nothing for these families rather than a zero, because
a zero is a real, healthy population. Read the replica whose
``omi_batch_pipeline_census_snapshot_timestamp_seconds`` is newest; never sum or
``max()`` the gauges themselves.

``oldest_age_seconds`` is ``-1`` when the stock has rows but no ageable clock
(the oldest-row projection returned nothing, the entry has no clock, or the only
rows carry a clock the query cannot order). It is ``0`` only for a genuinely
empty stock. A malformed clock on an otherwise readable stock is not a
measurement and is not reported as a small age.

**`LABELS`** = `('machine', 'state')`

**`UNDATED_OLDEST_AGE_SENTINEL`** = `-1.0`

**`UNITS`** = `Gauge('omi_batch_pipeline_census_state_units', 'Exact count of the registered stuck state. A stock with no sample export`

**`OLDEST_AGE`** = `Gauge('omi_batch_pipeline_census_state_oldest_age_seconds', 'Age of the oldest row in the registered stock, from its dec`

**`OBSERVED_AT`** = `Gauge('omi_batch_pipeline_census_state_observed_at_seconds', 'Unix time of the last successful sample for this stock. An`

**`SNAPSHOT_TIMESTAMP`** = `Gauge('omi_batch_pipeline_census_snapshot_timestamp_seconds', 'Unix time of the last completed census pass on this proce`

**`SAMPLE_FAILURES`** = `Counter('omi_batch_pipeline_census_sample_failures_total', 'Census stock samples that failed; the previous reading is re`

**`STOCKS`** = `Gauge('omi_batch_pipeline_census_registered_stocks', 'Registered stocks in this build, so a deploy that changes the voca`


## Functions

### `publish(samples: Mapping[str, Any], *, failures: Iterable[str] = (), now: float | None = None) -> int`

Publish one pass. Returns the number of stocks published.

Unknown keys are ignored so a rolling deploy that still holds old gauges
cannot publish a stock this build no longer declares. A failed stock keeps
its previous reading and its previous observation timestamp: the staleness
of that timestamp is the signal, and it must not be refreshed with a value
nobody measured.

## Internal functions

### `_labels(entry: CensusEntry) -> dict[str, str]`

### `_age(sample: Any, now: float) -> float`
