# `utils.sync.held_coverage`

<small>`utils/sync/held_coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/held_coverage.py)</small>

Read-only S1 proof for a held WAV, never an inference from its capture clock.

## class `HeldProof`

Decorators: `dataclass(frozen=True)`

- **`mapping`** = `dict`
- **`sample_start`** = `int`
- **`sample_count`** = `int`
- **`uncovered`** = `tuple[tuple[int, int], ...]`
- **`state`** = `str`

## Functions

### `proof(uid: str, path: str, meta: dict[str, Any]) -> HeldProof | None`

### `observe(decision: HeldProof, origin: str, outcome: str) -> None`

### `piece_state(uid: str, path: str, meta: dict[str, Any], context: dict[str, Any]) -> HeldProof | None`

### `covered_receipt(previous: dict[str, Any] | None = None) -> dict[str, Any]`
