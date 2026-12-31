# `utils.stt.provider_stream_end`

<small>`utils/stt/provider_stream_end.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/provider_stream_end.py)</small>

Who ended a live provider STT stream, with which close code, and how fast it served.

Vendor escalations (Modulate 2026-10-20) need three things listen did not record:
the vendor's own request id for a failed stream, the close code and closer on
*every* stream end (not only when the vendor sent an error frame), and
per-provider connect / first-text latency.

Each provider socket owns one ``ProviderStreamEnd`` latch. The first end it
observes is recorded once: a vendor error frame, close frame, clean EOF or
transport loss (``vendor``), our keepalive or done-wait timeout
(``us_timeout``), or our own teardown, whose cause the session sets as an
intent before closing (``us_client_gone``, ``us_drain`` for a pod restart,
``us_failover``). Our teardown with no recorded intent counts as
``us_client_gone``.

Labels are closed vocabularies only. Log lines carry bounded tokens, the
vendor's request id when it matches a strict id shape, and sanitized close
diagnostics; never user ids, audio, transcript or raw vendor text.

**`VENDOR`** = `'vendor'`

**`US_CLIENT_GONE`** = `'us_client_gone'`

**`US_DRAIN`** = `'us_drain'`

**`US_FAILOVER`** = `'us_failover'`

**`US_TIMEOUT`** = `'us_timeout'`

**`CLOSERS`** = `(VENDOR, US_CLIENT_GONE, US_DRAIN, US_FAILOVER, US_TIMEOUT)`

**`CODE_CLASSES`** = `('1000', '1001', '1006', '1011', '4xxx', 'other', 'none')`

**`PROVIDERS`** = `('modulate', 'soniox')`

**`POD_RESTART_CLOSE_CODE`** = `1012`

**`CANCELLED_DRAIN_RECORD_DELAY_SECONDS`** = `5.0`

**`OMI_STT_PROVIDER_STREAM_END_TOTAL`** = `Counter('omi_stt_provider_stream_end_total', 'Live-STT provider stream ends by bounded provider, closer and close-code c`

**`OMI_STT_PROVIDER_CONNECT_SECONDS`** = `Histogram('omi_stt_provider_connect_seconds', 'Seconds from the first live-STT provider connect attempt until the stream`

**`OMI_STT_PROVIDER_FIRST_TEXT_SECONDS`** = `Histogram('omi_stt_provider_first_text_seconds', 'Seconds from the first audio written to a live-STT provider stream unt`

**`REQUEST_ID_HEADERS`** = `('x-request-id', 'request-id', 'x-amzn-requestid', 'x-amz-request-id', 'x-correlation-id', 'x-trace-id', 'x-amzn-trace-i`

**`REQUEST_ID_FRAME_KEYS`** = `('request_id', 'requestId', 'trace_id', 'traceId', 'session_id', 'sessionId')`

**`_REQUEST_ID_RE`** = `re.compile('[A-Za-z0-9._:/=+;-]{1,128}')`

**`_HEADER_NAME_RE`** = `re.compile('[a-z0-9-]{1,64}')`

**`_MAX_LOGGED_HEADER_NAMES`** = `32`


## class `ProviderStreamEnd`

One provider stream's end-of-life record. Every method is thread-safe and never raises.

### `__init__(self, provider: str, ws: Any, *, clock: Callable[[], float] = time.monotonic) -> None`

### `recorded(self) -> bool`

`@property`

### `closing(self) -> bool`

`@property`

### `begin_close(self) -> None`

An owner is closing the transport and records after ``ws.close()``, once the close frames exist.

From here ``finish()`` and transport errors defer to that owner, so our
own close can neither latch early with no close code nor read as a vendor drop.

### `record_after_drain(self, *, cancelled: bool, closer: Optional[str] = None) -> None`

An owner's drain ended. A cancelled one usually left ``ws.close()`` to the abort that follows.

That abort records after its own close; this only backstops a cancel
nobody aborts, after ``CANCELLED_DRAIN_RECORD_DELAY_SECONDS``.

### `note_intent(self, closer: str) -> None`

The session's reason for closing this stream. The first intent wins.

### `note_frame(self, msg: Mapping[str, Any]) -> None`

### `note_vendor_error(self, reason: Optional[str]) -> None`

A vendor error frame ended the stream. Recorded at close, once its close frame is visible.

### `note_audio_sent(self) -> None`

### `note_text(self) -> None`

### `record(self, ws: Any = None, *, error: Optional[BaseException] = None, closer: Optional[str] = None, reason: Optional[str] = None, unless_closing: bool = False) -> bool`

Count and log this stream's end once. Returns whether this call recorded it.

``ws`` defaults to the transport the latch was opened with. An ``error``
that is not a transport failure attributes nothing, and a transport
error raised while an owner is closing defers to that owner's record:
either way the latch stays open for the teardown. So does a clean EOF
seen while an owner closes (that EOF is our own close), and an
``unless_closing`` record (``finish()`` with no owner) once an owner
has begun closing; that check and ``begin_close()`` share the lock.

**Internal methods**

### `_closer(self, closer: Optional[str], sent: Any, error: Optional[BaseException]) -> Optional[str]`

## class `_DetachedStreamEnd(ProviderStreamEnd)` *(internal)*

Class-level stand-in for a socket built without ``__init__``: observes and records nothing.

### `__init__(self) -> None`

### `recorded(self) -> bool`

`@property`

### `closing(self) -> bool`

`@property`

### `begin_close(self) -> None`

### `record_after_drain(self, *, cancelled: bool, closer: Optional[str] = None) -> None`

### `note_intent(self, closer: str) -> None`

### `note_frame(self, msg: Mapping[str, Any]) -> None`

### `note_vendor_error(self, reason: Optional[str]) -> None`

### `note_audio_sent(self) -> None`

### `note_text(self) -> None`

### `record(self, ws: Any = None, **_kwargs: Any) -> bool`

## Functions

### `bounded_closer(closer: Optional[str]) -> str`

### `close_code_class(code: Any) -> str`

### `bounded_request_id(value: Any) -> Optional[str]`

A vendor id only when it has a strict id shape; anything else is dropped, never logged.

### `teardown_closer(close_code: Any) -> str`

Our-side closer for a listen session ending with the client websocket's close code.

### `session_teardown_closer(host: Any) -> str`

``teardown_closer`` for a listen session host; a host without state is an ordinary teardown.

### `handshake_request_id(source: Any) -> tuple[Optional[str], Optional[str]]`

(header name, id) from a handshake response or rejection, or (None, None). Never raises.

### `frame_request_id(msg: Mapping[str, Any]) -> Optional[str]`

### `observe_connect_seconds(provider: str, seconds: float) -> None`

Never raises.

### `log_connect_rejection(provider: str, error: BaseException) -> None`

Log the vendor's request id and HTTP status for a refused handshake. Never raises.

### `transport_closer(error: BaseException, sent: Any = None) -> Optional[str]`

Closer implied by a transport failure, or None when ``error`` is not one.

A dropped connection or reset counts as ``vendor``: we did not end it, and
the provider side or the network path to it did. The code class (1006 for
no close frame) keeps a network drop separable from a vendor close frame.

### `stream_end_of(socket: Any) -> Optional[ProviderStreamEnd]`

The innermost provider latch under listen's socket wrappers, if any.

### `begin_stream_close(socket: Any) -> None`

An owner is about to close the provider transport under ``socket``. Never raises.

### `record_stream_end(socket: Any) -> None`

Record the end of the provider stream under ``socket`` after its owner closed the transport. Never raises.

### `note_stream_close_intent(socket: Any, closer: str) -> None`

Tell the provider stream under ``socket`` why the session is about to close it. Never raises.

## Internal functions

### `_headers(source: Any) -> Optional[Mapping[str, Any]]`

### `_log_handshake_header_names(provider: str, source: Any) -> None`

Once per provider per process: which headers the vendor returns (names only, never values).

### `_close_frames(ws: Any, error: Optional[BaseException]) -> tuple[Any, Any]`
