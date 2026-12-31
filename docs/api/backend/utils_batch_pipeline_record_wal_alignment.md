# `utils.batch_pipeline.record_wal_alignment`

<small>`utils/batch_pipeline/record_wal_alignment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_wal_alignment.py)</small>

Compare uploaded packets with writer-verified live custody manifests.

**`CLOCK_RATE`** = `48000`

**`ANCHOR_PACKETS`** = `4`


## class `Packet`

Decorators: `dataclass(frozen=True)`

- **`digest`** = `str`
- **`ticks`** = `int`
- **`start`** = `int`
- **`size`** = `int`
- **`source`** = `tuple[str, int, int] | None`

### `identity(self) -> tuple[str, int, int]`

`@property`

## Functions

### `index_live(live_runs: Sequence[Sequence[Packet]], check: Callable[[float], object]) -> dict[Anchor, Placement | None]`

### `overlap(wal: Sequence[Packet], live_runs: Sequence[Sequence[Packet]], live_index: Mapping[Anchor, Placement | None], check: Callable[[float], object]) -> dict[int, Placement]`

Return matched coordinates only if the ordered anchor placement is unique.

### `tick(timestamp: object) -> int`

## Internal functions

### `_anchors(packets: Sequence[Packet], check: Callable[[float], object]) -> Iterator[tuple[Anchor, int]]`
