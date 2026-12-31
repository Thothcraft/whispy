# `utils.sync.bridge_observation`

<small>`utils/sync/bridge_observation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/bridge_observation.py)</small>

Content-free, post-commit observations of stored sync speech transfers.

**`INCOMPLETE_REASONS`** = `('none', 'target_sync', 'segment_cap', 'receipt_cap', 'unsupported_content', 'invalid_timing', 'observation_error')`


## Functions

### `count_bucket(value: int) -> str`

### `seconds_bucket(value: float) -> str`

### `bridge_observation(reference: dict, transfers: list[tuple[list[dict], DonorDedupe]], *, operation: str, target_kind: str) -> dict`

Timing is an alarm only, never deletion authority. Incomplete is unknown.

Each transfer pairs original absolute donor segments with its DonorDedupe.
Intervals are unioned per source segment so overlapping live windows cannot
multiply the measured overlap. No ids or transcript content leave this module.

### `log_bridge_observation(observation: dict) -> None`

At-most-once attempt after commit; logging failure can lose the line.

## Internal functions

### `_donor_speech_span(segment: dict) -> tuple[float, float] | None`

Empty finite donor intervals contribute zero, without relaxing proof.
