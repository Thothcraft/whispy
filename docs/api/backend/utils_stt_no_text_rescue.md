# `utils.stt.no_text_rescue`

<small>`utils/stt/no_text_rescue.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/no_text_rescue.py)</small>

One bounded paid progress-rescue interval per managed listen session.

No text is ambiguous. A paid successor may decode the interval, but must not
inherit the rest of an arbitrarily long recording. At lease expiry the owner
replays unanswered capture into Parakeet using the ordinary recovery fences.

## class `NoTextRescue`

### `__init__(self, *, recovery_enabled: bool, clock: Callable[[], float] | None = None) -> None`

### `start(self, reason: str, *, capture_interval: tuple[int, int] | None = None) -> None`

### `note_transcript(self, segments: list[dict[str, Any]]) -> None`

Only capture-mapped text overlapping the stalled interval is evidence.

### `active(self) -> bool`

`@property`

### `remaining(self) -> float`

### `audio(self, provider: str, seconds: float) -> None`

### `can_admit(self, seconds: float) -> bool`

### `complete(self) -> None`

### `allow_window_rescue(self) -> bool`
