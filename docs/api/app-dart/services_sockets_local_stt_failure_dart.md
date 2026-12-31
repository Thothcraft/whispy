# `local_stt_failure.dart`

<small>`services/sockets/local_stt_failure.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/sockets/local_stt_failure.dart)</small>

## class `LocalSttFailure implements Exception`

A local transcription failure requiring explicit setup or input repair.
Audio stays in the polling buffer and the existing WAL; no billed fallback.
