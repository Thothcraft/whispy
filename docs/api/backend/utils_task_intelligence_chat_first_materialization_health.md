# `utils.task_intelligence.chat_first_materialization_health`

<small>`utils/task_intelligence/chat_first_materialization_health.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/chat_first_materialization_health.py)</small>

Read-only health reporting for Chat-first proactive materialization.

**`DEFAULT_STALE_AFTER_HOURS`** = `48`

**`SCHEDULED_WEEKDAY_UTC`** = `0`

**`SCHEDULED_HOUR_UTC`** = `14`

**`HEALTH_CHECK_WINDOW_DAYS`** = `14`

**`HEALTH_LOG_MARKER`** = `'chat_first_materialization_health'`

**`DELIVERED`** = `'delivered'`


## class `MaterializationHealthReport(TypedDict)`

- **`scope`** = `str`
- **`stale_after_hours`** = `int`
- **`window_start`** = `str | None`
- **`delivered`** = `int`
- **`dropped`** = `int`
- **`in_flight`** = `int`
- **`undated`** = `int`
- **`decided`** = `int`
- **`drop_rate`** = `float | None`
- **`dropped_by_source`** = `Dict[str, int]`
- **`delivered_by_source`** = `Dict[str, int]`
- **`dropped_by_block_type`** = `Dict[str, int]`

## Functions

### `summarize(documents: Iterable[Dict[str, Any]], *, scope: str, stale_after_hours: int, now: datetime, window_start: datetime | None = None) -> MaterializationHealthReport`

Bucket intent documents into delivered, dropped, in-flight, and malformed.

``window_start`` is recorded on the report only -- it does not filter
``documents`` here. The caller (``collect``) is responsible for having
already bounded the scan; this function just describes what period the
counts below cover, so a windowed and an all-time report never look alike
by accident.

### `collect(uid: str | None, limit: int | None, stale_after_hours: int, now: datetime, min_created_at: datetime | None = None, *, firestore_client: Any = None) -> MaterializationHealthReport`

### `render(report: MaterializationHealthReport) -> str`

### `is_scheduled_time(now: datetime) -> bool`

### `run_scheduled_check(now: datetime | None = None, *, collector: MaterializationHealthCollector = collect) -> MaterializationHealthStatus`

Emit one bounded weekly verdict for the routed decision-review signal.

Any durable drop is actionable: the stale-age boundary has already removed
in-flight intents, so a non-zero result is evidence that the single-client
materializer lost a card. Malformed undated rows alarm too because they make
the rate unknowable. A healthy verdict is routed too: the purpose of this
check is to force the deferred server-materialization decision, and silence
must not let a clean result drift into "never." The log intentionally carries
aggregate counts only; source labels and block payloads stay in the explicit
operator CLI output.

The scan is windowed to the last HEALTH_CHECK_WINDOW_DAYS: an all-time scan
both grows its own read cost forever and, because nothing ever deletes an
intent document, latches this verdict unhealthy permanently after the first
drop -- there would be no way back to healthy even after the underlying
cause is fixed. Windowing bounds the read to recent volume and lets the
verdict describe the current period, so it can clear again once a drop
ages out of the window. It also makes ``drop_rate`` a rolling-window figure
instead of an all-time one that a burst of drops can no longer move once a
year of delivered intents has accumulated behind it. One known gap from
windowing: a document with a missing or malformed ``created_at`` is
invisible to this filtered scan regardless of how recently it was written
(see ``_documents``); that class of corruption is not what this check is
for and remains reachable through the CLI's unwindowed run.

### `json_report(report: MaterializationHealthReport) -> str`

## Internal functions

### `_documents(uid: str | None, limit: int | None, min_created_at: datetime | None, *, firestore_client: Any = None) -> Iterator[Dict[str, Any]]`

Stream intent documents without requiring a composite Firestore index.

``min_created_at``, when given, adds one ``created_at >=`` inequality
filter. A lone filter on a single field needs no explicit index -- it is
served by Firestore's automatic per-field index -- so this stays index-free
exactly like ``llm_usage.get_global_top_features``'s
``collection_group("llm_usage").where("date", ">=", cutoff_id)``, the
existing precedent for a single-field range filter on a collection-group
query in this codebase. A *composite* (multi-field or field+order) shape
would need a registered index (see database/firestore_index_registry.py);
this query never grows past one filter, so it never needs one.

The filter also bounds the read itself: unfiltered, this was scanning
every intent ever written, with cost climbing in lockstep with the
collection's all-time size regardless of how much of it was recent.

Trade-off: Firestore excludes a document from a field filter's results
when that document is missing the field or holds a value of a different
type, independent of when the document was written. So a windowed scan
can never see a document with a missing or malformed ``created_at`` --
not "only an old one," but none, ever, no matter how fresh. That is an
acceptable gap here because ``ProactiveIntent.created_at`` is a required
field (models/chat_first.py), so a document missing it already bypassed
the normal write path; auditing for that class of corruption is what the
CLI's unwindowed run (``min_created_at=None``) is for.

### `_created_at(document: Dict[str, Any]) -> datetime | None`

### `_block_types(document: Dict[str, Any]) -> List[str]`
