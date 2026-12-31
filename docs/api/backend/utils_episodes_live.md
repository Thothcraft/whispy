# `utils.episodes.live`

<small>`utils/episodes/live.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/live.py)</small>

Live moment detection on the realtime transcript stream.

``trigger_realtime_integrations`` hands every new batch of final segments to
``observe_segments``. Segments accumulate per user until the moment ends:

- a pause: the next batch arrives at least ``MOMENT_PAUSE_SECONDS`` after the
  previous one;
- a rollover: the buffer reaches ``MOMENT_MAX_WORDS``. A conversation change
  carries its buffered speech into the next moment rather than spending a call;
- an interval: the buffer has spanned ``MOMENT_MAX_SECONDS`` of steady speech, or,
  for the first moment of a live stretch, ``FIRST_MOMENT_MIN_SECONDS`` and
  ``FIRST_MOMENT_MIN_WORDS`` (so the episode has a title within a minute);
- a session end: the pusher session closes, and the buffer stays available for a
  reconnect during one ``MOMENT_PAUSE_SECONDS`` window. If none arrives, the
  remaining tail is flushed as a moment. Finalization and wrap-up consume any
  buffer that remains.

A moment shorter than ``MOMENT_MIN_WORDS``, or one inside
``MOMENT_MIN_INTERVAL_SECONDS`` of the last flush, keeps accumulating instead
of costing a call; the bounded session-end flush can send a short terminal
tail. The buffer is in-process and bounded (TTL plus a size cap). If the process
crashes before a flush, finalization can apply every segment the live stream did
not (``service.on_conversation_finalized``).

Structure does not wait for a moment. The first speech of each conversation
attaches it to the live episode (``service.attach_conversation``, no model
call), so the app shows the episode, its start time and its member
conversations from the first words; the moments only fill in the notes.

Only users whose app can show episodes cost anything: attaching and ended
moments first check the client-capability marker
(``client_gate.client_seen_cached``, at most one Redis read per user per
process every couple of minutes, on ``db_executor``) and are dropped, counted,
when no capable client was seen.

**`BUFFER_TTL_SECONDS`** = `2 * 60 * 60`

**`MAX_BUFFERS`** = `5000`

**`MAX_BUFFERED_SEGMENTS`** = `400`

**`ACTIVITY_INTERVAL_SECONDS`** = `60`


## class `_Buffer` *(internal)*

Decorators: `dataclass`

- **`conversation_id`** = `str`
- **`source`** = `Optional[str]`
- **`first_wall`** = `float`
- **`last_wall`** = `float`
- **`segments`** = `list[dict[str, Any]]`
- **`carried`** = `list[MomentFragment]`
- **`words`** = `int`
- **`last_flush_wall`** = `float`
- **`last_arrival_at`** = `float`
- **`current_first_wall`** = `Optional[float]`
- **`session_ended`** = `bool`
- **`session_end_generation`** = `int`

## class `MomentTracker`

Per-user moment buffers. Thread-safe; never does I/O.

### `__init__(self) -> None`

### `observe(self, uid: str, segments: Sequence[Mapping[str, Any]], conversation_id: Optional[str], source: Optional[str], *, arrival_at: float, recorded_at: float) -> list[MomentInput]`

Returns the moments that ended with this batch (usually none, at most two).

### `flush(self, uid: str, conversation_id: Optional[str] = None, *, trigger: str = 'finalize') -> Optional[MomentInput]`

Hand a pending buffer to finalization or wrap-up; session ends never call this.

### `mark_session_end(self, uid: str, conversation_id: Optional[str]) -> Optional[int]`

Remember a session close and return its fence for the bounded carry timer.

### `flush_session_end(self, uid: str, conversation_id: Optional[str], generation: int) -> Optional[MomentInput]`

Flush only the still-ended buffer named by this timer, after reconnect time has elapsed.

### `clear(self) -> None`

**Internal methods**

### `_evict(self, now: float) -> None`

### `_moment(buf: _Buffer, trigger: str) -> MomentInput`

`@staticmethod`

### `_trim(buf: _Buffer) -> None`

`@staticmethod`

Keep carried plus current segments within the existing per-user bound.

## class `_SessionCounter` *(internal)*

Remembers each user's recent conversations, so each one is attached and counted once.

A few per user, not just the last: two devices capturing in parallel alternate batches,
and remembering only the last id re-attached (and re-counted) on every switch.

- **`RECENT_PER_USER`** = `6`

### `__init__(self, cap: int = MAX_BUFFERS) -> None`

### `first_moment(self, uid: str, conversation_id: str) -> bool`

### `activity_due(self, uid: str, conversation_id: str) -> bool`

Coalesce retained batches into a minute clock, independent of notes calls.

### `recorded_origin(self, uid: str, conversation_id: str) -> Optional[dict[str, Any]]`

### `remember_origin(self, uid: str, conversation_id: str, row: Mapping[str, Any]) -> None`

### `clear(self) -> None`

## Functions

### `async on_realtime_segments(uid: str, segments: Sequence[Mapping[str, Any]], conversation_id: Optional[str], source: Optional[str] = None) -> None`

Fire-and-forget: never blocks or fails the realtime fan-out.

### `async on_session_end(uid: str, conversation_id: Optional[str]) -> None`

Carry speech across reconnects, then flush it if the session is gone for good.

## Internal functions

### `async _attach_if_client_seen(uid: str, conversation_id: str, source: Optional[str], started_at: datetime, *, first: bool = True, ended_at: Optional[datetime] = None) -> str`

Retained speech: open/join or advance activity, with no model call.

### `async _moment_if_client_seen(uid: str, moment: MomentInput) -> str`

One ended moment: spend only when the user's app can show episodes.

### `async _flush_session_end_after_timeout(uid: str, conversation_id: str, generation: int) -> None`

Let same-session reconnects reuse the buffer, then commit an unclaimed tail as a moment.
