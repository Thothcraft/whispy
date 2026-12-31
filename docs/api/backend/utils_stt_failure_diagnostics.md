# `utils.stt.failure_diagnostics`

<small>`utils/stt/failure_diagnostics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/failure_diagnostics.py)</small>

Closed, content-free categories for handled transcription failures.

**`_TRANSPORT_EXCEPTION_CLASSES`** = `frozenset({'ConnectionClosed', 'ConnectionClosedError', 'ConnectionClosedOK', 'ConnectionResetError', 'ConnectionAborted`

**`CONNECTION_LOSS_CAUSES`** = `frozenset({'remote_close_normal', 'remote_close_error', 'keepalive_timeout', 'abnormal_close', 'clean_eof', 'reset', 'ti`

**`_STAGES`** = `{'_save_wav': 'upload_save', '_prepare_voice_message_url': 'storage_prepare', 'get_syncing_file_temporal_signed_url': 's`

**`_ERROR_KINDS`** = `{'FileNotFoundError': 'file_missing', 'PermissionError': 'permission', 'CouldntDecodeError': 'audio_decode', 'VADAudioDe`


## class `TransportFailureFields(NamedTuple)`

- **`exception_class`** = `str`
- **`received_close_code`** = `int`
- **`sent_close_code`** = `int`
- **`close_cause`** = `str`
- **`session_age_bucket`** = `str`

## Functions

### `frame_close_code(frame: object) -> int`

A close frame's wire code, or -1 when no valid frame was observed.

### `session_age_bucket(age_seconds: float) -> str`

### `transport_failure_fields(error: BaseException, age_seconds: float) -> TransportFailureFields`

Never serialize exception text, close reasons, or arbitrary class names.

Separate received/sent codes distinguish a remote close from our own 1011
keepalive timeout. -1 means no close frame was observed in that direction.

### `connection_loss_cause(error: BaseException) -> str`

Bucket a transport exception by close frames and class, never by text.

### `transcription_failure_categories(error: BaseException) -> tuple[str, str]`

Inspect bounded traceback/cause shapes, never messages or frame values.
