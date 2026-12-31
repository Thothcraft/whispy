# `utils.stt.soniox_wire_ledger`

<small>`utils/stt/soniox_wire_ledger.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/soniox_wire_ledger.py)</small>

Receiver-observed provenance carried through the managed Soniox queue.

No provenance is inferred from duration, VAD, wall time or adjacent packets.
Unknown sends still consume compact provider time at the wire boundary.

**`MAX_PENDING_PREDICTIONS`** = `64`


## class `LedgerAudio(bytes)`

- **`spans`** = `tuple[tuple[int, int], ...]`

### `__new__(cls, data: bytes, spans: tuple[tuple[int, int], ...]) -> 'LedgerAudio'`

## class `SonioxProviderClock`

Reported padding anchors, with irreversible per-transport association loss.

A normal single acknowledgment racing PCM may leave the cursor uncertain.
Ambiguous acknowledgments cannot identify a future control, even if that
control is the only pending one and its report conserves emitted PCM.

- **`mode`** = `'reported'`

### `__init__(self, sample_rate: int) -> None`

### `placeable(self) -> bool`

`@property`

### `pending_from(self) -> int | None`

`@property`

### `finalize_written(self) -> None`

### `write_failed(self) -> None`

### `begin_audio(self) -> bool`

### `end_audio(self, length: int) -> None`

### `begin_finalize(self) -> int`

### `response(self, message: dict[str, Any]) -> int`

### `close(self) -> None`

Settle successful controls and release occupancy once at receive end.

**Internal methods**

### `_update_state(self) -> None`

### `_record_settled(self, outcome: str, count: int) -> None`

### `_settle_controls(self, outcome: str, count: int | None = None) -> None`

### `_lose_association(self, outcome: str = 'mismatch') -> None`

### `_raced(self, settled: int) -> int`

## class `OrderedSonioxProviderClock(SonioxProviderClock)`

Bounded FIFO predictions; association loss locks this transport forever.

- **`mode`** = `'ordered'`

### `__init__(self, sample_rate: int) -> None`

### `pending_from(self) -> int | None`

`@property`

### `begin_audio(self) -> bool`

### `end_audio(self, length: int) -> None`

### `begin_finalize(self) -> int`

### `invalidate(self, outcome: str = 'unverified', *, association_lost: bool = True) -> None`

### `write_failed(self) -> None`

### `response(self, message: dict[str, Any]) -> int`

### `close(self) -> None`

**Internal methods**

### `_record_settled(self, outcome: str, count: int) -> None`

## Functions

### `observed_audio(data: bytes, epoch: Any, spans: tuple[tuple[int, int], ...]) -> LedgerAudio`
