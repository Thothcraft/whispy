# `utils.logging_config`

<small>`utils/logging_config.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/logging_config.py)</small>

Severity-aware logging config for services running on GKE / Cloud Logging.

On GKE the Cloud Logging agent classifies anything a container writes to
**stderr** as ERROR severity, and stdout as INFO/DEFAULT. Python's default
``logging.StreamHandler`` (and ``logging.basicConfig``) targets stderr, so
routine INFO request logs were being ingested as ERROR — drowning out real
failures and producing false-positive alert noise (issues #9136, #9138, #9135).

``configure_split_stream_logging`` routes records below WARNING to stdout and
WARNING/ERROR/CRITICAL to stderr so Cloud Logging severities map correctly,
while preserving the default ``levelname:name:message`` format.

**`NOISY_HTTP_CLIENT_LOGGERS`** = `('httpx', 'httpcore', 'google.resumable_media')`

**`NEMO_LOGGER_NAME`** = `'nemo_logger'`

**`REPETITIVE_NEMO_MESSAGE_MARKERS`** = `('Timestamps requested, setting decoding timestamps to True', 'are ignored by Lhotse dataloader', 'You are using a non-t`


## class `SuccessfulHealthAccessFilter(logging.Filter)`

Suppress only Uvicorn's routine successful probe access records.

Platform request logs and failed probes remain available. Unknown record
shapes pass through so a Uvicorn format change cannot hide failures.

### `filter(self, record: logging.LogRecord) -> bool`

## class `CloudRunAccessFilter(logging.Filter)`

Drop every Uvicorn access record on Cloud Run.

Cloud Run already writes one ``run.googleapis.com/requests`` entry per
request, with status, latency and URL, so the stdout access line is a
duplicate. GKE services (listen, pusher) have no such platform log and keep
their access lines.

### `filter(self, record: logging.LogRecord) -> bool`

## class `RepetitiveNeMoMessageFilter(logging.Filter)`

Drop NeMo's per-batch timestamps and Lhotse dataloader chatter.

### `filter(self, record: logging.LogRecord) -> bool`

## class `_MaxLevelFilter(logging.Filter)` *(internal)*

Only allow records strictly below ``level`` (keeps errors off stdout).

### `__init__(self, level: int) -> None`

### `filter(self, record: logging.LogRecord) -> bool`

## Functions

### `running_on_cloud_run() -> bool`

### `configure_health_access_logging() -> None`

Install once on the emitting logger, independent of its handlers.

### `quiet_http_client_loggers() -> None`

### `quiet_repetitive_nemo_logs() -> None`

### `configure_split_stream_logging(level: int = logging.INFO, *, stdout: Optional[TextIO] = None, stderr: Optional[TextIO] = None) -> None`

Configure the root logger to split records across stdout/stderr by severity.

INFO/DEBUG go to stdout (Cloud Logging severity INFO); WARNING and above go
to stderr (severity ERROR). Replaces any existing root handlers so it is safe
to call in place of ``logging.basicConfig``.
