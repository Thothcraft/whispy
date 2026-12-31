# `transcription_allowance_cache.dart`

<small>`services/capture/transcription_allowance_cache.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/transcription_allowance_cache.dart)</small>

## class `TranscriptionAllowanceCache`

Last-known-good S16 snapshot for the STT resolver.

Memory first, then the persisted copy so a failed refresh does not drop a
known basic user onto a billed socket.

### `clear()`

### `_readPersisted()`
