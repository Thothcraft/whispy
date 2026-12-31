# `server.v1.edge_timeline`

<small>`server/v1/edge_timeline.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/edge_timeline.py)</small>

Edge-local observations, UTC minute index and durable context reports.

**`MINUTE`** = `timedelta(minutes=1)`

**`INTERVAL`** = `10 * MINUTE`

**`PROMPT_VERSION`** = `'timeline-report-1'`

**`REPORT_FIELD_CATALOG`** = `{'system_health': 'device load, memory, uptime and notable resource pressure', 'digital_activity': 'foreground apps, win`

**`REPORT_DEFAULT_FIELDS`** = `['system_health', 'digital_activity', 'physical_activity', 'wireless_context', 'insights']`

**`REPORT_DEFAULT_INTERVAL_MIN`** = `10`

**`REPORT_INTERVAL_CHOICES`** = `(10, 15, 30, 60, 360, 720, 1440)`

**`_WORD`** = `re.compile('[A-Za-z]{3,}')`

**`_NOISE_RUN`** = `re.compile('[^\\w\\s]{4,}')`

**`SOURCE_LABELS`** = `{'thothd': 'Desktop daemon', 'thoth-ext': 'Browser extension'}`

**`_DAEMON_FRESH`** = `timedelta(minutes=15)`

**`_TIMELINE_SKIP_SCHEMAS`** = `frozenset({'ble.rssi.v1', 'radio.ble.v1', 'radio.wifi.v1', 'net.link.v1', 'context.descriptors.v1', 'context.state.v1', `

**`_INGEST_SKIP_KINDS`** = `frozenset({'imu.window', 'ble.rssi'})`

**`_ZONE_NAMES`** = `{'L': 'Left', 'M': 'Middle', 'R': 'Right', 'NEAR': 'near', 'FAR': 'far'}`


## class `Minute(Base)`

- **`user_id`** = `owner_column()`
- **`minute`** = `Column(DateTime(timezone=True), primary_key=True)`
- **`clocked`** = `Column(Boolean, nullable=False, default=False)`

## class `ObservationRow(Base)`

- **`user_id`** = `owner_column()`
- **`device`** = `Column(String(255), primary_key=True)`
- **`event_id`** = `Column(String(255), primary_key=True)`
- **`minute`** = `Column(DateTime(timezone=True), nullable=False)`
- **`body`** = `Column(JSON().with_variant(JSONB(), 'postgresql'), nullable=False)`

## class `Report(Base)`

- **`user_id`** = `owner_column()`
- **`start`** = `Column(DateTime(timezone=True), primary_key=True)`
- **`status`** = `Column(String(20), nullable=False, default='pending')`
- **`revision`** = `Column(Integer, nullable=False, default=0)`
- **`result`** = `Column(JSON(none_as_null=True).with_variant(JSONB(none_as_null=True), 'postgresql'))`
- **`retry_at`** = `Column(DateTime(timezone=True))`

## class `Observation(BaseModel)`

- **`id`** = `str`
- **`ts`** = `AwareDatetime`
- **`kind`** = `str`
- **`device`** = `str`
- **`label`** = `str`
- **`detail`** = `str | None`
- **`duration_s`** = `float | None`
- **`confidence`** = `float | None`
- **`source_id`** = `str | None`

## class `ObservationBatch(BaseModel)`

- **`observations`** = `list[Observation]`

## class `ReportContent(BaseModel)`

- **`summary`** = `str`
- **`activities`** = `list[str]`
- **`uncertainty`** = `list[str]`
- **`fields`** = `dict[str, str]`
- **`insights`** = `list[str]`

## class `ReportConfigBody(BaseModel)`

- **`interval_minutes`** = `int | None`
- **`fields`** = `list[str] | None`

## Functions

### `bucket(stamp, width = 1)`

### `clock()`

### `prune_retention()`

Drop timeline rows older than the retention window. Runs on the
collector's hourly cadence — the raw audio files use the same clock on
the edge side (see edge._prune_audio).

### `owner_column()`

### `report_config(db, user_id)`

Per-owner report template: which fields the agent fills and how often.
Stored as app_doc(kind='report_config', doc_id='default').

### `parse_report(output)`

Accept JSON surrounded by a fence or a short model preamble.

### `require_owner(user, scope = None)`

### `record(db, user_id, events, *, mutable = False)`

Write observations and invalidate affected reports in the caller's transaction.

### `invalidate_reports(db, user_id, minutes)`

### `remove_legacy(db, user_id, kind, doc_id)`

### `record_legacy(db, user, kind, doc)`

Project existing local activity and desktop recordings on their normal write path.

### `async ingest(request: Request, db = Depends(get_db))`

`@router.post('/observations')`

### `observations(db, user_id, start, end, limit)`

### `timeline(response: Response, minutes: int = Query(60, ge=1, le=1440), end: AwareDatetime | None = None, user = Depends(get_current_user), db = Depends(get_db))`

`@router.get('')`

### `get_report_config(user = Depends(get_current_user), db = Depends(get_db))`

`@router.get('/report-config')`

### `put_report_config(body: ReportConfigBody, user = Depends(get_current_user), db = Depends(get_db))`

`@router.put('/report-config')`

### `compact_evidence(events, byte_limit, per_label = 6)`

### `chat_evidence(db, user_id, context)`

### `backfill_legacy()`

### `system_observation(sources)`

### `daemon_activity(db, user_id, start)`

Events pushed by local collectors (thothd, browser extension) through
the timeline ingest key. They already live in the observation store —
this surfaces them to /v1/activity and reports each source's liveness.

### `async collect_forever()`

### `async report_forever()`

### `record_node_evidence(db, user_id, rows)`

## Internal functions

### `_retention_days() -> int`

### `_degenerate(text)`

Reject a summary that is punctuation noise (e.g. 'The ……??…**…??..',
'The content is ..?.. …') — it satisfies min_length=1 but carries no
information. Require enough real words (letters, len>=3) and no long
runs of punctuation/unicode noise.

### `_owner_id(db)`

### `_advance(db, user_id, model, column, latest, width)`

### `_tick(events)`

### `_claim_report()`

### `_finish_report(user_id, start, revision, status, result = None, delay = None)`

### `_node_evidence_kind(evidence_key: str) -> str`

Lane kinds the apps render directly — occupancy predictions from room
nodes and calibrated activity predictions from wearables get their own
lanes; everything else stays physical.

### `_node_prediction(evidence_key: str, value: str)`

Task-model predictions (radar presence/zone, wearable activity) →
(kind, label, detail) the timelines render directly; None otherwise.
