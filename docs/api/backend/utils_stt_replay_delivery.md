# `utils.stt.replay_delivery`

<small>`utils/stt/replay_delivery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/replay_delivery.py)</small>

Audio-time pacing and bounded, ordered live delivery behind a replay prefix.

**`REPLAY_WALL_BUDGET`** = `25.0`

**`REPLAY_CONNECT_SECONDS`** = `5.0`

**`REPLAY_PREFIX_SECONDS`** = `REPLAY_WALL_BUDGET - REPLAY_CONNECT_SECONDS`

**`LIVE_TAIL_SECONDS`** = `REPLAY_WALL_BUDGET + 1.0`

**`TAIL_RESIDENCE_SECONDS`** = `28.0`

**`SHUTDOWN_CLEANUP_SECONDS`** = `2.0`

**`REPLAY_RATES`** = `{'soniox': 1.0, 'modulate': 1.0, 'deepgram': 1.0, 'parakeet': 1.0}`

**`TAIL_CATCHUP_CEILINGS`** = `{'soniox': 2.0, 'modulate': 2.0, 'deepgram': 2.0, 'parakeet': 4.0}`

**`TAIL_CATCHUP_FLOOR_SECONDS`** = `1.0`

**`REPLAY_PACKET_BYTES`** = `16 * 1024`

**`WRITER_SLOT_SECONDS`** = `2.0`

**`BIRTH_LEDGER_MAX`** = `8192`


## class `AudioDeliveryExpired(TimeoutError)`

A queued live audio frame outlived its absolute capture-age deadline.

## class `RecoveryWriteStalled(TimeoutError)`

A paced recovery write outlived our own episode budget or slot bound.

The vendor socket is still open; we stopped waiting. It is a local
delivery bound (``replay_send_stalled``, censored), never ``connection_lost``,
which would vote against the successor's health (FC-local-bound-as-provider-death).

## class `RecoveryWriterPace`

Opt-in per-recovery-leg wire cadence shared with the typed limits.

Sustained writes stay at or below ``rate`` audio time plus the bounded
jitter allowance of queued-plus-in-flight bytes. The rate is the leg's
catch-up ceiling, not its sustained pace: admission (``ReplayPacer``) sets
the sustained wire rate and only raises it while the live tail holds a
backlog. There is no catch-up credit: slots advance from the previously
armed slot (sub-frame timer oversleep is absorbed, not accumulated), and a
stall of one frame or longer rebases on the clock, so a blocked write never
earns debt that a resumed transport could burst with.

### `__init__(self, sample_rate: int, rate: float, budget: Callable[[], float | None] = lambda: None) -> None`

### `async throttle(self, nbytes: int, deadline: float | None = None) -> None`

Wait until this frame's earliest write start. The wait is
interruptible in <=WRITER_SLOT_SECONDS chunks so an episode deadline
or a dead leg can't hold the loop, but the slot itself is never
released early. A queued frame's absolute deadline applies even when
the next slot is already due.

### `note_write(self, nbytes: int) -> float`

Record the write start immediately before ws.send.

### `complete_write(self) -> None`

Clamp the armed slot to the actual completion — a write that ran
long keeps its slot in the future; a fast one keeps start+duration.

### `write_bound(self, deadline: float | None = None) -> float`

Per-write transport bound during recovery: 2s, episode left, and the
queued frame's remaining absolute deadline — never a send after expiry.

## class `ReplayPacer`

### `__init__(self, sample_rate: int, successor: str, socket: Any = None, limits: ReplayLimits | None = None) -> None`

### `async send(self, socket: Any, data: bytes, start: int, active: Callable[[], bool], *, replay: bool, admitted: bool = False, deadline: float | None = None, catchup: bool = False) -> bool`

## class `BirthLedger`

Bounded (start, end, born) first-admission intervals for live capture.

A retry must never reset the live-audio residence clock, so each interval
stores only its first admission; lookups return the containing interval's
stamp. The ledger is pruned at every capture cut and coalesces adjacent
intervals (earliest born wins) when it would exceed the entry bound.

### `__init__(self) -> None`

### `__len__(self) -> int`

### `note(self, start: int, end: int, born: float | None = None) -> float`

### `lookup(self, sample: int) -> float | None`

### `prune_before(self, sample: int) -> None`

**Internal methods**

### `_coalesce(self) -> None`

## class `TailPacket`

One live-capture packet held for paced delivery behind a replay prefix.

Decorators: `dataclass`

- **`start`** = `int`
- **`data`** = `bytes`
- **`received`** = `float`
- **`admitted`** = `bool`

## class `ReplayTailSocket`

Keep live input ordered and paced after prefix admission, without a lock.

The receiver's supervisor owns the tail task. At real-time input, <=26s
PCM is retained here; overload rejects the leg instead of dropping audio,
and no accepted packet may wait past the hard residence bound. While the
tail holds more than TAIL_CATCHUP_FLOOR_SECONDS of audio the pump drains
it at the pacer's catch-up rate, so audio held through a dial, a prefix,
a client burst or a missed slot is recovered instead of carried as a
permanent lag until the bound is hit.

### `__init__(self, socket: Any, pacer: ReplayPacer, tail: deque[TailPacket], host: Any, *, source: str = 'unknown', birth: 'BirthLedger | None' = None, retire_interval: Callable[[int], int] | None = None, write_wait_seconds: float | None = None) -> None`

### `__getattr__(self, name: str) -> Any`

### `is_connection_dead(self) -> bool`

`@property`

### `typed_death_reason(self) -> str | None`

`@property`

### `normalized_death_reason(self) -> str`

`@property`

### `mark_tail_full(self) -> None`

### `send(self, data: bytes, start_sample: int | None = None) -> bool`

### `send_admitted_audio(self, data: bytes, spans: Any) -> bool`

### `start_tail(self, *, draining: bool = False) -> None`

### `active(self) -> bool`

### `finalize(self) -> None`

### `finish(self) -> None`

### `take_tail(self) -> deque[TailPacket]`

Transfer unwritten capture before aborting a leg without a replay ring.

Freeze the pump synchronously so cancellation cannot mutate the handed
off packets. Confirmed writes are debited; an ambiguous write remains
owed to the successor. The original capture timestamps stay intact.

### `async drain_and_close(self) -> None`

**Internal methods**

### `_tail_bound_bytes(self) -> float`

### `_catchup_floor_bytes(self) -> float`

### `_retire_expired(self) -> None`

Retire live intervals past the residence bound through the same
metered cut as a prefix budget cut, then continue with the fresh
suffix — one expired interval is audio loss, not provider death.

### `_start_pump(self) -> None`

### `async _pump_tail(self) -> None`

### `_debit_pending_write(self) -> bool`

### `_retain_idle_onset(self) -> None`

## Functions

### `family(socket: Any, fallback: str = 'unknown') -> str`

### `socket_replay_limits(socket: Any, family_name: str = 'unknown') -> ReplayLimits`

Typed endpoint limits: selected target declaration, then adapter, then
the safe default. Never a guessed family map.

### `tail_catchup_rate(limits: ReplayLimits, family_name: str) -> float`

Audio-time multiple the live tail may drain a held backlog at: the
endpoint's sustained rate times the configured catch-up multiple, capped by
the family ceiling. Equal to the sustained rate when the switch is off or
the family is unknown, so an unidentified endpoint never runs ahead.

### `async paced_send(send: Callable[[], Awaitable[Any]], pace: RecoveryWriterPace, deadline: float | None = None)`

One recovery-leg wire write inside ``pace.write_bound``, typed by whose bound expired.

### `enable_recovery_writer_pace(socket: Any, sample_rate: int, limits: ReplayLimits, budget: Callable[[], float | None]) -> None`

Opt a recovery leg's real transport into writer cadence at the tail's
catch-up ceiling, so the transport can carry a backlog drain the admission
pacer allows. Managed wrappers and initial ordinary/PTT legs never see
this call.

### `async await_frozen_writes(socket: Any, deadline: float | None) -> bool`

Wait until the leg's send queue has written every audio frame that was
enqueued when this call began — the frozen prefix boundary, not the live
queue that keeps extending behind it.

### `replay_packets(chunks: tuple[tuple[int, bytes], ...], max_frame_bytes: int | None = None) -> Iterator[tuple[int, bytes]]`

Coalesce adjacent s16le capture spans; bound copies and preserve gaps.

### `raw_transport(socket: Any) -> Any`

Unwrap ReplayTailSocket/LiveLeg/Gated/Recording layers to the raw
provider transport owner whose tasks and wire must be aborted.

### `async abort_replay_socket(socket: Any, timeout: float = 2.0) -> None`

Close a rejected replay leg, including its adapter's tasks and transport.
``timeout`` is one total wall bound shared by the task wait and the
transport close; a spent budget still cancels and attempts an immediate
abort rather than awaiting a dead provider. The provider stream end is
recorded after the transport close, when its close frames exist.

### `bounded_snapshot(ring: Any, source: str, successor: str, *, rate: float | None = None, wall_seconds: float | None = None, birth: BirthLedger | None = None) -> tuple[tuple[int, bytes], ...]`

Keep the newest unanswered AUDIO duration; capture gaps consume no quota.

Called only after the actual successor is constructed so its declared rate,
not the requested family's, sizes the retained audio. Live intervals whose
first admission (``birth`` ledger) is already past the residence bound are
cut through the same metered policy: everything older than the last expired
live span is discarded once and the fresh suffix still ships.

## Internal functions

### `_next_audio_slot(previous: float, duration: float, now: float) -> float`

Advance the armed audio slot from the previous slot, not the observed
send/write time: sub-frame timer oversleep is absorbed instead of
accumulating drift, while a slip of one frame or longer rebases on the
clock so it never banks catch-up credit.

### `async _abort_replay_socket(socket: Any, timeout: float) -> None`
