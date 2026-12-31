# `chat_evidence_reference.dart`

<small>`models/chat_evidence_reference.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/models/chat_evidence_reference.dart)</small>

## enum `ChatEvidenceReferenceKind`

### `fromWire(Object? value)`

## enum `ChatEvidenceReferenceState`

### `fromWire(Object? value)`

## class `ChatEvidenceReference`

A decoded wire reference retained for forward compatibility.
Mobile chat intentionally renders no evidence UI; a future navigator may
render screen evidence from these references.

### `toJson()`

### `_map(Object? value)`

### `_metadataValue(Object? value, int depth)`

### `_put(Map<String, dynamic> json, String key, Object? value)`

## class `ChatEvidenceReferenceEnvelope`

The evidence envelope remains part of the ServerMessage wire contract and
is decoded for forward compatibility. Mobile chat intentionally renders no
evidence UI today; a future navigator may render screen evidence.

### `tryFromJson(Object? value)`

### `_schemaVersion(Object? value)`

### `toJson()`
