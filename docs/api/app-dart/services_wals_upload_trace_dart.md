# `upload_trace.dart`

<small>`services/wals/upload_trace.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/upload_trace.dart)</small>

## class `UploadTrace`

Measures how long a sealed recording file waits on the phone before the
server accepts it, and which upload gate last held it. Measurement only: it
never decides whether or when anything uploads, and losing it changes
nothing. Held in memory; a restarted app reports `none` for older waits.

The value travels as one header on the upload,
`sealed=<epoch>;first=<epoch>;gate=<label>;attempts=<n>`, for the oldest
file in the batch. Labels are a closed set the server also enforces.

### `noteGate(String gate)`

An upload pass was held back for [gate]. Unknown labels become `other`.
