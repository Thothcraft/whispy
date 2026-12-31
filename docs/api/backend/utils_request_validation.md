# `utils.request_validation`

<small>`utils/request_validation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/request_validation.py)</small>

Edge-case request validation helpers (multipart form-JSON, calendar dates,
sync filenames, image chunks, and reusable Query parameter aliases).

Body validation convention: JSON request bodies are validated by FastAPI's
native mechanism — declare the body param as a Pydantic model
(``data: YourRequestModel``) and FastAPI + Pydantic handle parsing, type
checking, and 422-on-malformed. Do NOT hand-parse with ``data: dict`` +
``data.get()`` + manual HTTPException; that pattern is being phased out (see
Phase 1.2 of the schema SSOT plan). This module does NOT centralize body
validation — it only holds helpers for the cases FastAPI's native mechanism
does not cover (multipart/form-data JSON-string fields, multi-field calendar
date validation, filename timestamp parsing, chunked-upload envelopes).

**`MAX_IMAGE_CHUNK_TOTAL`** = `4096`


## class `ImageChunkEnvelope(BaseModel)`

- **`id`** = `str`
- **`index`** = `int`
- **`total`** = `int`
- **`data`** = `str`

### `validate_index_within_total(self)`

`@model_validator(mode='after')`

### `validate_against_cached_total(self, cached_total: int | None) -> None`

## Functions

### `parse_form_json(model_type: type[ModelT] | type[dict[str, Any]], raw_value: str, field_name: str) -> ModelT | dict[str, Any]`

Validate a JSON string submitted in a multipart/form-data field.

FastAPI cannot apply normal JSON body validation to string form fields. Keep
this helper as the single boundary for those endpoints so malformed JSON and
non-object payloads consistently fail with 422 before any I/O work.

### `normalize_required_webhook_url(external_integration: dict[str, Any]) -> None`

### `backfill_app_home_url_from_auth_steps(external_integration: dict[str, Any]) -> None`

### `validate_calendar_date(value: str | None, field_name: str = 'date') -> str | None`

Validate YYYY-MM-DD strings as real calendar dates and return the original string.

### `parse_timezone_aware_datetime(value: str, field_name: str) -> datetime`

### `parse_sync_filename_timestamp(path: str, *, enforce_window: bool = True) -> int | float`

Parse and validate the unix timestamp in a sync upload/segment filename.

Upload filenames are expected to end with _<unix-seconds-or-millis>.bin;
VAD segment files are named <unix-seconds-or-millis>.wav. The returned
timestamp is UTC seconds and is safe to pass to fromtimestamp(...,
tz=timezone.utc). Capture times may sit ahead of the server clock within
the shared future-skew tolerance (utils.sync.capture_clock); beyond it or
malformed values are rejected. Pre-2024 values keep their raw identity;
storage normalizes them to receipt time unless the early-clamp switch is off.

``enforce_window=False`` skips the plausibility window for internal
WAL/VAD clock reads: segment names are derived as source capture time plus
a speech offset, so a name derived from an admitted near-tolerance source
can legitimately sit past the window. Admission boundaries (staging) keep
the default and own the window check.
