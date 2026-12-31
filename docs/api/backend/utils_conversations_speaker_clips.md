# `utils.conversations.speaker_clips`

<small>`utils/conversations/speaker_clips.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/speaker_clips.py)</small>

Assemble one speaker clip from a session's verified decoded cache.

**`SAMPLE_RATE`** = `16000`

**`MAX_CLIP_SECONDS`** = `15.0`


## Functions

### `verified_clip(session: AudioChunkReadSession, start: float, end: float, *, windows: Optional[List[Tuple[float, float]]] = None, store: Optional[str] = None) -> Tuple[Optional[bytes], str]`

Assemble at most 15s from the invocation's generation-pinned decoded cache.

No downloads, padding, or interpolation. Only a tolerance-sized leading or
trailing edge may be trimmed; an internal missing extent refuses the clip.
Used only when the exact base midpoint clip cannot embed. Inventory/decoded
coverage validation has already admitted this session. Cuts are inward and
the sum of pieces has an integer 240,000-sample budget, even on mixed grids.

## Internal functions

### `_inward_sample(bound: float, origin: float, *, exclusive_end: bool) -> int`

Cut inward on this chunk's grid, snapping only arithmetic roundoff.

Subtracting epoch-sized floats loses low bits. Bound that uncertainty by
the operands' ULPs rather than treating a fractional sample as an integer.
An end index includes only complete samples before the exclusive end.
