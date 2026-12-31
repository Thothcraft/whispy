# `utils.live_speaker_collapse`

<small>`utils/live_speaker_collapse.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/live_speaker_collapse.py)</small>

Bounded, observational collapse signal; never an input to speaker decisions.

**`COLLAPSE_SEGMENT_THRESHOLD`** = `10`

**`COLLAPSE_REJECTION_THRESHOLD`** = `3`


## class `LiveSpeakerCollapseMonitor`

Decorators: `dataclass`

- **`voice`** = `tuple[int, str] | None`
- **`consecutive_segments`** = `int`
- **`rejected_matches`** = `int`
- **`emitted`** = `bool`
- **`recent_segments`** = `deque[str]`
- **`recent_matches`** = `deque[str]`

### `observe(self, speaker_id: int, scope: str, segment_id: str) -> bool`

### `match(self, speaker_id: int, scope: str, segment_id: str, *, accepted: bool) -> bool`

**Internal methods**

### `_signal(self) -> bool`
