# `models.capture_window_proof`

<small>`models/capture_window_proof.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/capture_window_proof.py)</small>

Bounded, receiver-only accepted-send proof. Never part of a storage schema.

## class `CaptureWindowProof`

Decorators: `dataclass(frozen=True)`

- **`epoch`** = `str`
- **`window`** = `Tuple[float, float]`
- **`accepted_run`** = `Tuple[float, float]`

### `matches(self, window: Optional[Tuple[float, float]]) -> bool`

### `union(self, other: 'CaptureWindowProof') -> Optional['CaptureWindowProof']`
