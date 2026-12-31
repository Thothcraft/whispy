# `capture_policy.dart`

<small>`services/capture/capture_policy.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_policy.dart)</small>

## class `CapturePolicy`

The durable authorization for every capture path.

The representation is deliberately small and strict because it is read by
the native background capture implementations as well as by Dart.  Keep
the field names, types, and version semantics aligned with the platform
parsers and with `test/fixtures/capture_policy.json`.

### `tryParse(String? encoded)`

Parses an encoded canonical policy, returning null for every invalid
representation.  Callers choose the appropriate fail-closed fallback.
