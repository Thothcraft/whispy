# `utils.batch_pipeline.repair_lineage`

<small>`utils/batch_pipeline/repair_lineage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/repair_lineage.py)</small>

Durable record of the projection inputs a missing-input repair must not change.

The original intake context lives only inside the staged audio, which is the
artifact a repair replaces. Admission therefore records the fields projection
uses to choose a conversation, exactly as frozen into that audio, plus each
unit's frozen language decision, beside the immutable intake record. A repair
restages with these recorded values; it never re-derives either from the
retried request, whose clock bounds the router re-normalizes against the
current server time (Luna r2).

**`LINEAGE_KEYS`** = `('recording_session_id', 'audio_start_seconds', 'audio_end_seconds', 'geolocation', 'capture_evidence_claims')`

**`LANGUAGE_KEYS`** = `('stt_language', 'stt_language_evidence', 'stt_language_confidence', 'stt_language_probe_seconds')`


## Functions

### `lineage_record(context: dict | None) -> str`

Canonical JSON: Firestore rejects nested arrays that capture claims may hold.

### `recorded_lineage(record: str) -> dict`

### `language_proof(language: str, decision) -> dict`

The frozen language fields of one staged unit, as admission records them for a later repair.
