# `utils.sync.live_cap_capture`

<small>`utils/sync/live_cap_capture.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/live_cap_capture.py)</small>

Bounded, sample-ordered custody for out-of-order live admission decisions.

Provider queue callbacks can precede the receiver's decision for older capture.
No source is published until the existing PCM bound/age or an explicit barrier;
only adjacent samples under the same owner, rate, month and wall clock can join.

## class `CaptureSpan`

Decorators: `dataclass`

- **`first`** = `int`
- **`data`** = `bytearray`
- **`rate`** = `int`
- **`timestamp`** = `float`
- **`owner`** = `str | None`
- **`opened`** = `float`

### `end(self) -> int`

`@property`

### `seconds(self) -> float`

`@property`

## class `OrderedCapture`

### `__init__(self) -> None`

### `seconds(self) -> float`

`@property`

### `add(self, first: int, data: bytes, rate: int, timestamp: float, owner: str | None) -> None`

### `take(self, bound: float, *, force: bool) -> list[CaptureSpan]`

## Internal functions

### `_joins(left: CaptureSpan, right: CaptureSpan) -> bool`
