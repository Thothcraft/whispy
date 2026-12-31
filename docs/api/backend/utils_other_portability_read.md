# `utils.other.portability_read`

<small>`utils/other/portability_read.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/portability_read.py)</small>

Read context for user-data portability exports.

An export stream runs owner reads inside a ``PortabilityReadContext`` scope. In
that scope, encrypted-field reads fail closed: ``encryption.decrypt`` returns its
input unchanged on failure (a display-oriented fallback), which is acceptable for
UI but must never let a truncated or foreign-key blob sail through a portability
export as if it were plaintext.

## class `PortabilityReadCancelled(Exception)`

The export's owning request disconnected; stop reading user data.

## class `PortabilityReadVerificationError(RuntimeError)`

An encrypted field could not be verified as successfully decrypted.

## class `PortabilityReadContext`

### `__init__(self, cancelled: Optional[threading.Event] = None) -> None`

### `cancel(self) -> None`

### `check(self) -> None`

## class `portability_read_scope`

Context manager scoping a PortabilityReadContext for the current context.

### `__init__(self, context: Optional[PortabilityReadContext] = None) -> None`

### `__enter__(self) -> PortabilityReadContext`

### `__exit__(self, *exc_info: object) -> None`

## Functions

### `current_portability_read() -> Optional[PortabilityReadContext]`

### `check_portability_read() -> None`

Cooperative cancellation point; a no-op outside an export scope.

### `verified_encrypted_read(raw: Any, decoded: Any) -> Any`

Reject an encrypted field whose decrypt returned its input unchanged.

``encryption.decrypt`` falls back to returning the ciphertext on error.
Under a portability scope that fallback means the payload never decrypted —
exporting it would either corrupt the archive or leak ciphertext — so it is
a hard failure. Outside a scope this is a pass-through.

### `iter_portability_guarded(iterable)`

Yield from a query stream with a cancellation check around each read.

The underlying iterator is closed when this wrapper exits for any reason —
normal exhaustion, an exception, or generator ``close()`` — so a cancelled
export does not leave a live Firestore stream behind.
