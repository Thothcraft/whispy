# `utils.memory.import_write_guard`

<small>`utils/memory/import_write_guard.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/import_write_guard.py)</small>

**`IMPORT_WRITE_BLOCK_MODE_ENV`** = `'MEMORY_IMPORT_WRITE_BLOCK_MODE'`

**`IMPORT_MEMORY_SOURCES`** = `frozenset({'apple_notes', 'calendar', 'chatgpt', 'chatgpt_memory_log', 'claude', 'claude_memory_log', 'gmail', 'google_c`

**`IMPORT_MEMORY_TAGS`** = `frozenset({'apple_notes', 'calendar', 'chatgpt', 'claude', 'gmail', 'google_calendar', 'import', 'local_files', 'onboard`

**`IMPORT_METADATA_KEYS`** = `frozenset({'import_kind', 'importer_version', 'source_artifact_id', 'source_account_hash', 'external_id'})`

**`PER_FILE_LOCAL_IMPORT_TAGS`** = `frozenset({'projects', 'documents', 'downloads', 'recent_file'})`


## Functions

### `normalized_import_marker(value: Any) -> Optional[str]`

### `is_per_file_local_import_tags(tags: Any) -> bool`

True for per-file local_files import items (one memory per indexed file).

These carry no durable signal — up to 2800 path facts per onboarding scan —
and historically buried users' real memories (bulk-purged server-side in
July 2026). They are dropped unconditionally, independent of
MEMORY_IMPORT_WRITE_BLOCK_MODE, so desktop clients released before the
scanner stopped emitting them cannot recreate the spam.

### `import_write_violation(payload: Mapping[str, Any]) -> Optional[dict[str, Any]]`

### `import_write_violation_for_guard(payload: dict[str, Any]) -> Optional[dict[str, Any]]`

`import_write_violation`, except per-file local-file items are exempt.

The memory endpoints acknowledge-and-drop per-file items without
persisting them; letting the guard see them would 409 an old desktop
build's whole onboarding batch in enforce mode before the drop can
happen, defeating the backstop.

### `import_write_block_mode() -> str`
