# `utils.capture.coverage_crossdevice`

<small>`utils/capture/coverage_crossdevice.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/capture/coverage_crossdevice.py)</small>

Cross-device finalization adapter for the coverage authority.

Bounded completed snapshots only; no extra STT/LLM calls. The existing group
writer fences the speech and metadata used for every member. No secondary
segments are appended, no discard/deletion is performed, and audio is untouched.

**`FLAG`** = `'CAPTURE_COVERAGE_MODE'`

**`MAX_SNAPSHOTS`** = `7`

**`SHADOW_SAMPLE_PERCENT`** = `5.0`

**`MAX_PAIRS`** = `12`

**`MAX_KEYS`** = `8`


## Functions

### `reconcile(uid: str, candidate_id: str, other_ids: list[str]) -> bool`

Return serving selection; a serving abstention must not fall into old grouping.

Default shadow only observes and leaves incumbent behavior intact. Serve
replaces the legacy automatic group decision, including on failed evidence.

## Internal functions

### `_observe(decision) -> None`

### `_alias_group(uid: str, rows: dict[str, dict[str, Any]], fingerprints: dict[str, str], group_id: str) -> None`
