# `utils.other.playback_identity`

<small>`utils/other/playback_identity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/playback_identity.py)</small>

Playback identity from an ordered immutable source manifest, never encoded size alone.

**`_RAW_FRAGMENT_MARKERS`** = `('raw_source_start', 'pcm_sha256', 'raw_end')`


## class `PlaybackSourceChanged(RuntimeError)`

No immutable source manifest can justify bytes under this artifact key.

## Functions

### `playback_manifest_recovery_enabled() -> bool`

Kill switch for failed-merge retries; unset enables bounded recovery.

### `source_fingerprint(chunks: list[dict[str, Any]]) -> str | None`

### `resolve_sources(audio_file: dict[str, Any], chunks: list[dict[str, Any]]) -> list[dict[str, Any]]`

Resolve current entries only when the complete immutable manifest matches.

### `validate_sources(audio_files: list[dict[str, Any]], chunks: list[dict[str, Any]]) -> None`

Refuse changed sources under a stamped identity, including mid-build overwrite.

### `retain_aliases(audio_files: list[dict[str, Any]], previous: list[dict[str, Any]]) -> list[dict[str, Any]]`

Keep recent client handles while rebuilding groups, without trusting old artifacts.

Aliases resolve to the *current* group/identity, never the old cached bytes.
A bounded history avoids growing the conversation document on every append.
Splits only retain an alias when one new group covers its entire old source.
