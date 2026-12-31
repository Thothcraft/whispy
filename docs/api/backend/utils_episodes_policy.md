# `utils.episodes.policy`

<small>`utils/episodes/policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/policy.py)</small>

Pure episode boundary and reconciliation rules. No I/O, no model calls.

A moment either continues the open episode, closes it for a deterministic
reason (the hard cap, a long gap, two different calendar events), or lands in
the ambiguous middle where Jev decides whether the user moved on, from the gap,
the source and the speaker set. Overlapping captures from another device of
the same occasion always continue: they add a source, not a new episode.

**`CONTINUE`** = `'continue'`

**`ASK`** = `'ask'`

**`NEW`** = `'new'`

**`REJOINABLE_CLOSE_REASONS`** = `frozenset({'gap', 'idle'})`

**`_WORD`** = `re.compile('[^\\W_]+', re.UNICODE)`

**`_STOP`** = `frozenset({'the', 'a', 'an', 'to', 'for', 'and', 'of', 'on', 'at', 'in', 'with', 'my', 'me', 'i'})`


## class `MomentFacts`

Decorators: `dataclass(frozen=True)`

- **`conversation_id`** = `str`
- **`source`** = `Optional[str]`
- **`started_at`** = `datetime`
- **`ended_at`** = `datetime`
- **`calendar_identity`** = `Optional[str]`
- **`speakers`** = `frozenset[str]`

## class `Boundary`

``action`` is continue, ask, new (no open episode) or close with ``reason``.

Decorators: `dataclass(frozen=True)`

- **`action`** = `Literal['continue', 'ask', 'new', 'close']`
- **`reason`** = `Optional[CloseReason]`
- **`gap_seconds`** = `Optional[float]`
- **`source_changed`** = `bool`
- **`parallel`** = `bool`

## Functions

### `owned_member_ids(episode: Mapping[str, Any] | None) -> list[str]`

Stored member ids count only as a list of strings. Any other shape owns nothing (fail open).

### `utc(value: Any) -> Optional[datetime]`

### `is_live(episode: Optional[Mapping[str, Any]]) -> bool`

### `idle_close_due(episode: Optional[Mapping[str, Any]], now: datetime) -> bool`

A live episode with no speech for the close gap is over; reads close it lazily.

### `hard_cap_due(episode: Optional[Mapping[str, Any]], at: datetime) -> bool`

The hard span cap belongs to the whole episode, including every member conversation.

### `rejoinable_closed_episode(episode: Optional[Mapping[str, Any]], started_at: datetime, finished_at: Optional[datetime]) -> bool`

Whether a late sync clip may rejoin this closed episode.

The clip's span must meet the closed occasion the way a live conversation's
first words meet an open one: reach into its documented window
(``started_at``..``closed_at`` — the close, not the last live moment, is
the occasion's recorded end, and speech the live stream never carried is
exactly what that window still covers), begin within the continue gap
before its start (separate device clocks), or start within the continue gap
after its end. Audio from an occasion already over stays out.

### `boundary(episode: Optional[Mapping[str, Any]], moment: MomentFacts) -> Boundary`

### `resolve_ask(decision: Boundary, p_same: Optional[float]) -> Boundary`

Jev's answer for an ambiguous boundary; no answer falls back to the cheap rules.

### `speaker_keys(segments: Sequence[Mapping[str, Any]]) -> frozenset[str]`

### `similarity(left: str, right: str) -> float`

### `match_saved_tasks(items: Sequence[Mapping[str, Any]], saved: Sequence[Mapping[str, Any]]) -> dict[str, Optional[str]]`

item id -> the saved task it became, or None. Each saved task matches one item at most.

## Internal functions

### `_tokens(text: str) -> set[str]`
