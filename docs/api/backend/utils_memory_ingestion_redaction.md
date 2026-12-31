# `utils.memory_ingestion.redaction`

<small>`utils/memory_ingestion/redaction.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory_ingestion/redaction.py)</small>

## Functions

### `redact_text(text: str, *, source_event_id: str, id_factory: StableIdFactory, hmac_key: str | None, payload_path: str | None = None) -> tuple[str, list[RedactionRecord]]`

### `redact_payload(value: Any, *, source_event_id: str, id_factory: StableIdFactory, hmac_key: str | None, path: str = '$') -> tuple[Any, list[RedactionRecord]]`
