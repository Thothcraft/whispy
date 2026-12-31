# `utils.conversations.llm_input_dedupe`

<small>`utils/conversations/llm_input_dedupe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/llm_input_dedupe.py)</small>

Exact effective-input fingerprints, stored only after successful feature output.

No transcript or prompt is stored in the fingerprint fields. Unsupported input
objects fail closed instead of silently stringifying two distinct inputs alike.

**`SKIPPED`** = `Counter('conversation_llm_input_dedupe_skipped_total', 'Successful conversation feature input reused', ['feature'])`

**`MISSES`** = `Counter('conversation_llm_input_dedupe_misses_total', 'Conversation feature calls evaluated with no reusable input', ['f`

**`CHECKPOINT_ERRORS`** = `Counter('conversation_llm_input_dedupe_checkpoint_errors_total', 'Input hash matched but the stored output checkpoint wa`

**`QUALITY_REGENERATIONS`** = `Counter('conversation_notes_quality_regenerations_total', 'Admitted single quality-regeneration attempts for visible unc`

**`QUALITY_FILTER_HASH`** = `'notes_quality_filter_input_hash'`

**`NOTES_HASH`** = `'notes_llm_input_hash'`

**`NOTES_OUTPUT_HASH`** = `'notes_llm_output_hash'`

**`L1_HASH`** = `'l1_llm_input_hash'`

**`INSTALLED_DEPENDENCY_VERSIONS`** = `tuple(((name, distribution_version(name)) for name in ('pydantic', 'langchain-core')))`

**`ROUTING_SOURCES`** = `('llm/model_config.py', 'llm/model_constants.py', 'llm/clients.py', 'llm/providers.py', 'llm/jev_client.py', '../config/`


## Functions

### `canonical(value: Any) -> Any`

### `routing_digest() -> str`

`@lru_cache(maxsize=1)`

### `stable_implementation(feature: str) -> str`

### `implementation_digest(feature: str) -> str`

### `fingerprint(feature: str, inputs: Any) -> str`

### `notes(uid: str, conversation: Any, prefix: Any, generate, hashes: dict[str, str] | None, **kwargs)`

### `output_fingerprint(output: Any) -> str`

### `invalidate_l1(uid: str, conversation: Any, *, db_client: Any = None) -> bool`

A flag-off successful replacement must not leave an older hash trusted.

Metadata only: no memory/transcript/output mutation. The update-time fence
preserves a newer checkpoint if a peer completed while this read was in flight.

### `l1_input(uid: str, conversation: Any, inputs: Any, *, db_client: Any = None) -> tuple[str | None, bool]`

### `l1_succeeded(uid: str, conversation: Any, digest: str | None, *, db_client: Any = None) -> bool`

## Internal functions

### `_legacy_implementation_digest(feature: str) -> str`

`@lru_cache(maxsize=2)`

### `_fingerprint(feature: str, inputs: Any, implementation: str) -> str`

### `_matches(saved: str | None, feature: str, inputs: Any, digest: str) -> bool`

### `_stored(uid: str, conversation: Any, *, db_client: Any = None) -> dict[str, Any]`

### `_notes_packet_identity(uid: str) -> dict[str, Any]`

### `_scaled_notes_identity(prefix: Any) -> dict[str, Any] | None`

### `_quality_violation(structured: dict[str, Any]) -> NotesQualityRepairReason | None`

### `_claim_quality_repair(uid: str, conversation: Any, row: dict[str, Any], key: str) -> bool`
