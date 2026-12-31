# `services.error_class_sentinel`

<small>`services/error_class_sentinel.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/error_class_sentinel.py)</small>

Error-class sentinel sweep: detect new or surging ERROR+ classes in prod.

Every 15 minutes Cloud Scheduler POSTs the sweep route. The sweep reads the
trailing hour of ERROR+ Cloud Logging entries for the transcription fleet
(backend, backend-sync, backend-sync-backfill, backend-integration,
backend-listen, and the prod-omi-gke batch/pusher/listen pods), fingerprints
each entry into an error class, compares hourly counts against a 7-day Redis
baseline, and bumps the firing counter for classes that are new (>= 20/h) or
surging (>= 50/h and >= 5x their span-decayed baseline mean). The Grafana rule
``omi-error-class-firing`` pages on that counter's increase; the firing gauge
is display-only, and ``omi-error-class-sweep-silent`` is the dead-man.

Why a scheduled job and not a log-based metric: a fingerprint needs multi-line
traceback stitching and id-normalized message templates, which log-metric label
extractors (single-entry regexes) cannot express. Loki log alerting was retired
(LOG_CONSOLIDATION.md) and every Monitoring-policy provisioning entry point is
workflow-owned under ``.github/``, so the detector ships as this sweep - the
same shape as the other backend-sync scheduler sweeps.

Container stderr arrives as severity=ERROR regardless of app level, so app
levels are parsed from the message: WARNING classes alert at doubled
thresholds, INFO never alerts. Every failure mode fails closed: a read error,
permission denial, or truncation suppresses alerting for that tick and reports
it through the sweep counter. The logging read runs as a dedicated
least-privilege SA (``omi-errclass-sentinel``, roles/logging.viewer only),
impersonated per request from the runtime identity - backend-runtime itself
never holds project-wide log access. Fingerprints and counts only - this
module never logs or stores raw entry payloads.

**`PROJECT_ID`** = `'based-hardware'`

**`LOGGING_ENTRIES_LIST_URL`** = `'https://logging.googleapis.com/v2/entries:list'`

**`LOGGING_READ_SCOPE`** = `'https://www.googleapis.com/auth/logging.read'`

**`LOGGING_SA`** = `'omi-errclass-sentinel@based-hardware.iam.gserviceaccount.com'`

**`LOG_PAGE_SIZE`** = `1000`

**`LOG_MAX_PER_PASS`** = `60000`

**`LOG_REQUEST_TIMEOUT_SECONDS`** = `30`

**`VIEW_LAG`** = `timedelta(minutes=20)`

**`WINDOW`** = `timedelta(hours=1)`

**`NEW_THRESH`** = `20`

**`SURGE_THRESH`** = `50`

**`SURGE_MULT`** = `5`

**`SCOPE`** = `'((resource.type="cloud_run_revision" AND (resource.labels.service_name="backend" OR resource.labels.service_name="backe`

**`EXCL_CHATTY`** = `' AND NOT textPayload=~"^(WARNING|INFO|DEBUG)"'`

**`ONLY_WARNING`** = `' AND textPayload=~"^WARNING"'`


## Functions

### `window_bounds(now: datetime) -> tuple[datetime, datetime]`

### `log_filter(start: datetime, end: datetime, extra: str = '') -> str`

### `logging_session() -> Any`

AuthorizedSession for the dedicated logging-viewer SA (impersonated).

The sentinel runs inside backend-sync but its read identity is
omi-errclass-sentinel, minted per-request via token creator, so
backend-runtime itself never gains project-wide log access. Any failure
here (SA missing, binding missing, ADC unavailable) propagates to the
caller and fails the tick closed as permission_denied.

### `read_log_entries(*, start: datetime, end: datetime, extra: str = '', session: Any = None, max_entries: int = LOG_MAX_PER_PASS) -> dict[str, Any]`

One bounded paged read; ``{'entries', 'truncated', 'errors', 'status'}``.

### `evaluate_window(entries: list[dict], *, now_epoch: int, client: Any) -> dict[str, Any]`

Fingerprint, baseline, and classify one window's entries (sync).

### `fire_alerts(fired: list[dict[str, Any]]) -> int`

Stamp the paging signal, raise the display gauge, log one line per class.

The alert rule keys on the last-fired timestamp: freshly fired means
``time() - max(gauge)`` is small, a live-but-idle instance's frozen value
ages out of the window, and a dead instance's series goes stale and drops
out of the query entirely. The fired counter is dashboard history.

### `async run_error_class_sweep() -> dict[str, Any]`

Scheduler entrypoint; blocking work runs on the db executor.

## Internal functions

### `_iso_z(value: datetime) -> str`

### `_bucket_of(timestamp: str | None, fallback_epoch_hour: int) -> int`

### `_thresholds(level: str) -> tuple[int, int]`

### `_tick(client_factory: Callable[[], Any] = baseline_db.baseline_client, session_factory: Callable[[], Any] | None = None, now: datetime | None = None) -> dict[str, Any]`
