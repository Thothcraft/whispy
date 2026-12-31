# `utils.stt.edge_shadow`

<small>`utils/stt/edge_shadow.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/edge_shadow.py)</small>

D2 edge shadow: mirror a uid-hash cohort's raw audio to listen-edge.

Plan D, D2 (omi-knowledge-base projects/backend-target-architecture/
plan-d-realtime-gateway.md). For sessions in the cohort, listen sends a copy
of every decoded client frame (raw payload plus its capture position) and its
own VAD gate's window probabilities to listen-edge's ``/v1/shadow``. The edge
decodes the frames, runs the same gate, and exports the agreement. Nothing
comes back and nothing reaches a provider.

The live session never waits on the mirror. ``offer`` only appends to a
bounded queue; one background task owns the socket. A full queue, a failed
connect, a failed or slow send, or an edge close stops mirroring for the rest
of the session (a gap would desynchronize the edge's decoder anyway).

Wire format: see ``backend/edge/src/shadow.rs`` (protocol v1).

Kill switch: ``EDGE_SHADOW_PERCENT`` (default 0). Mirroring also needs
``EDGE_SHADOW_URL``; ``EDGE_SHADOW_TOKEN`` is sent when set.

**`PROTOCOL_VERSION`** = `1`

**`MIRRORED_CODECS`** = `frozenset({'opus', 'opus_fs320', 'pcm8', 'pcm16'})`

**`QUEUE_MESSAGES`** = `1024`

**`CONNECT_TIMEOUT_SECONDS`** = `2.0`

**`SEND_TIMEOUT_SECONDS`** = `2.0`

**`UNKNOWN_ORIGIN`** = `2 ** 64 - 1`

**`_FRAME`** = `struct.Struct('>BQI')`

**`_GATE_START`** = `struct.Struct('>BHBBddIQ')`

**`_WINDOWS_HEAD`** = `struct.Struct('>BHI')`

**`_OPEN`** = `struct.Struct('>BHQQ')`

**`OUTCOMES`** = `('completed', 'queue_full', 'connect_failed', 'send_failed', 'edge_closed')`


## class `GateTap`

Reports one VAD gate's windows and opens to the mirror.

The gate calls ``chunk`` after scoring each chunk and ``opened`` on a
SILENCE -> SPEECH transition. The first chunk announces the gate
(``GATE_START``) with its origin, so the edge can align its own gate.

### `__init__(self, mirror: 'EdgeShadowMirror', gen: int)`

### `chunk(self, gate: Any, start_sample: Optional[int], first_ordinal: int, probs: Sequence[float], agc: bool)`

### `opened(self, chunk_start: int, preroll_start: int) -> None`

### `renew(self) -> 'GateTap'`

The gate restarted its VAD state: report it as the next gate.

## class `EdgeShadowMirror`

One session's mirror: a bounded queue and a sender task.

### `__init__(self, url: str, *, codec: str, sample_rate: int, session_id: str, token: str = '', queue_messages: int = QUEUE_MESSAGES, connect: Callable[..., Any] = websockets.connect)`

### `start(self, spawn: Callable[..., 'asyncio.Task[Any]']) -> None`

### `offer(self, message: bytes) -> None`

Queue one message without waiting. Never raises.

### `frame(self, start_sample: int, decoded_samples: int, payload: bytes) -> None`

Copy one client frame. Never raises into the session.

### `tap(self) -> GateTap`

A tap for a newly built gate; each gets the next generation.

### `close(self) -> None`

Session over: flush what is queued, then close the socket. Never raises.

**Internal methods**

### `_abandon(self, error: Exception) -> None`

Last resort: anything unexpected ends the mirror, never the session.

### `_stop(self, outcome: str) -> None`

### `_cancel(self) -> None`

### `_finish(self, outcome: str) -> None`

### `async _run(self) -> None`

## Functions

### `shadow_percent() -> float`

``EDGE_SHADOW_PERCENT`` in [0, 100]; anything else is 0 (off).

### `in_cohort(uid: str, percent: float) -> bool`

Static uid-hash cohort: the same uid is always in or out at a given percent.

### `session_key(session_id: str) -> str`

Hashed session key for the edge's logs; never a uid.

### `encode_frame(start_sample: int, decoded_samples: int, payload: bytes) -> bytes`

### `encode_gate_start(gen: int, *, agc: bool, active: bool, speech_threshold: float, continue_threshold: float, hangover_ms: float, origin_sample: Optional[int]) -> bytes`

### `encode_windows(gen: int, first_ordinal: int, probs: Sequence[float]) -> bytes`

### `encode_open(gen: int, chunk_start: int, preroll_start: int) -> bytes`

### `attach_tap(gate: Any, receiver: Any) -> None`

Give a newly built gate a tap when the receiver's session is mirrored.

Looks the factory up on the receiver's class, so test doubles without one
are left alone. Never raises.

### `session_mirror(receiver: Any) -> Optional[EdgeShadowMirror]`

The listen receiver's mirror, started on the first call if its session is in the cohort.

Only single-channel server-STT sessions have capture positions
(``receiver.capture_timeline``), so only they are mirrored. The percent is
checked first: at the default 0 nothing else is read. Never raises.

### `maybe_start(*, uid: str, session_id: str, codec: str, sample_rate: int, spawn: Callable[..., 'asyncio.Task[Any]']) -> Optional[EdgeShadowMirror]`

Start a mirror if this session is in the cohort; otherwise None.

Never raises: the shadow must not affect whether a session starts.
