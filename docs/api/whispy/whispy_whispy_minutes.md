# `whispy.whispy.minutes`

<small>`whispy/whispy/minutes.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/minutes.py)</small>

Canonical minute reading — ``thoth-minute/v1`` (§9/§10).

Reads both canonical ``thoth-minute/v1`` manifests and every legacy
chunk-oriented manifest (``thoth-minute-manifest/v7`` and earlier),
normalizing in memory to :class:`MinuteManifest`.

Legacy terminology mapping:

- ``expected_chunks`` / ``expected_seconds`` → expected second count
- ``chunk_index`` / ``second_index``         → second offset index
- ``chunks`` / ``seconds``                   → per-second entries
- ``chunk_seconds``                          → seconds-per-entry granularity

Low-level byte/frame buffering inside drivers may still be called
"chunks"; this module only removes chunk as the *domain* temporal unit.

**`MINUTE_DIR_RE`** = `re.compile('^\\d{8}_\\d{4}$')`

**`LEGACY_MANIFEST_SCHEMAS`** = `frozenset({'thoth-minute-manifest/v7', 'thoth-minute-manifest/v6', 'thoth-minute-manifest/v5'})`

**`_LEGACY_KEY_MAP`** = `{'chunk_index': 'second_index', 'expected_chunks': 'expected_seconds', 'stored_chunks': 'stored_seconds', 'analyzed_chun`


## Functions

### `minute_id_timestamp(minute_id: str) -> Optional[float]`

Epoch seconds encoded by a ``YYYYMMDD_HHMM`` minute id (local tz).

### `read_minute(minute_dir: Any) -> MinuteManifest`

Read one minute directory into a canonical :class:`MinuteManifest`.

Accepts canonical ``thoth-minute/v1`` manifests (``minute.json``, as
written by :func:`write_minute_manifest`) directly and legacy v5–v7
manifests (``manifest.json``) via normalization. When both exist the
canonical file wins — it is the migrated source of truth. Never
mutates files on disk.

### `write_minute_manifest(minute_dir: Any, manifest: MinuteManifest) -> Path`

Write a canonical ``thoth-minute/v1`` manifest (new writers only).

### `iter_minute_dirs(root: Any) -> List[Path]`

All minute directories under a capture root (label subdirs included).

## Internal functions

### `_strip_chunk_terms(value: Any) -> Any`

Recursively rename legacy chunk keys → second terminology.

Applied to every legacy-derived structure (progress blocks, prediction
timelines, per-source metadata) so the canonical MinuteManifest never
carries domain-level ``chunk`` fields. Driver-internal byte buffering
may still use the word; it must not appear here.

### `_parse_iso(value: Any) -> Optional[float]`

### `_legacy_seconds(manifest: Dict[str, Any]) -> List[Dict[str, Any]]`

Per-second entries from a legacy manifest (chunks or seconds).

### `_legacy_predictions(minute_dir: Path, manifest: Dict[str, Any]) -> List[Dict[str, Any]]`

Normalize predictions.json timeline + manifest model_predictions.
