# `services.capture_wedge`

<small>`services/capture_wedge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/capture_wedge.py)</small>

Capture-wedge detector for the self-heal job.

Reads ``vad_gate_metrics`` structured log entries through the read-only Cloud
Logging ``entries.list`` API — never a local or production database query —
and finds uids whose pendant streams wedge silent. Detection runs two bounded
reads over the trailing 10 minutes: one filtered to true zero-byte sessions,
then one filtered to positive-byte sessions for the candidate uids only. Every
failure mode is closed: a truncation, an oversized candidate set, or a read
error suppresses all pushes and cohort claims for the tick; nothing here
writes user data.

**`LOGGING_ENTRIES_LIST_URL`** = `'https://logging.googleapis.com/v2/entries:list'`

**`LOGGING_READ_SCOPE`** = `'https://www.googleapis.com/auth/logging.read'`

**`LOG_PAGE_SIZE`** = `1000`

**`LOG_MAX_ENTRIES`** = `10000`

**`LOG_REQUEST_TIMEOUT_SECONDS`** = `30`

**`CANDIDATE_WINDOW`** = `timedelta(minutes=10)`

**`ZERO_STREAK_MIN`** = `6`

**`MAX_CANDIDATES_PER_TICK`** = `50`

**`WEDGE_NUDGE_TITLE`** = `"Omi isn't receiving audio"`

**`WEDGE_NUDGE_BODY`** = `'Your pendant connection looks stuck. Open Omi and reconnect the device. Nothing was deleted.'`

**`WEDGE_NUDGE_DATA`** = `{'push_type': 'capture_recovery', 'action': 'repair_device'}`

**`_ACTION_MODES`** = `frozenset({'detect', 'nudge', 'heal'})`

**`_NUDGE_MODES`** = `frozenset({'nudge', 'heal'})`


## Functions

### `zero_session_log_filter(window_start: datetime, now: datetime) -> str`

The verbatim Cloud Logging filter for true zero-byte sessions.

### `positive_session_log_filter(candidate_uids: list[str], window_start: datetime, now: datetime) -> str`

The verbatim Cloud Logging filter for positive-byte sessions of candidate uids.

### `read_vad_gate_metrics_entries(*, project_id: str, filter_string: str, session: Any = None, max_entries: int = LOG_MAX_ENTRIES) -> dict[str, Any]`

Page Cloud Logging for one bounded ``vad_gate_metrics`` filter.

Returns ``{'entries', 'truncated', 'errors'}``. A non-200 response or a
transport failure increments ``errors``; collecting ``max_entries`` with a
``nextPageToken`` still outstanding marks ``truncated``. Both are
fail-closed signals for the caller — never logged and then ignored.

### `zero_streak_candidates(entries: list[Mapping[str, Any]]) -> dict[str, int]`

Map each wedged uid to its zero-tuple streak from a zero-filtered read.

Only ``jsonPayload`` entries count, only ``transcription_source == 'omi'``
sessions, and a uid is rejected outright when any of its rows carries
``onboarding_session_id`` or a multi-channel marker.

### `positive_bytes_uids(entries: list[Mapping[str, Any]]) -> set[str]`

uids that produced audio in the positive-filtered read — not wedged.

### `run_capture_wedge_check(*, mode: str, dry_run: bool = False, uid_allowlist: frozenset[str] | None = None, now: datetime | None = None, project_id: str | None = None, firestore_client: Any = None, entries_reader: Callable[..., dict[str, Any]] | None = None, send_push: Callable[..., int] | None = None) -> dict[str, int]`

One wedge-detection pass; returns bounded counters for the tick event.

``detect`` counts and claims the first-seen cohort only. ``nudge``/``heal``
also send the repair push after transactionally claiming the 24h cooldown.
A read error, truncation, or an oversized candidate set short-circuits
before any claim or push — the detector never acts on partial evidence.

## Internal functions

### `_emit(event: str, **fields: Any) -> None`

### `_isoformat_z(value: datetime) -> str`

### `_num(payload: Mapping[str, Any], key: str) -> float | int | None`

### `_is_true_zero_tuple(payload: Mapping[str, Any]) -> bool`

### `_default_push(uid: str, title: str, body: str, data: Mapping[str, Any]) -> int`
