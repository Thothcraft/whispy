# `utils.conversations.audio_inventory`

<small>`utils/conversations/audio_inventory.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/audio_inventory.py)</small>

Compare a conversation's audio manifest with its listed objects, without reading audio.

**`SAMPLE_RATE`** = `16000`


## Functions

### `finite_number(value: Any) -> Optional[float]`

### `chunk_actual_bounds(chunk: Mapping[str, Any]) -> Optional[Tuple[float, Optional[float]]]`

``(start, end)`` extent of one listed object; ``end=None`` is unbounded.

### `window_covered(extents: List[Tuple[float, float]], start: float, end: float) -> bool`

Whether the union of actual extents covers ``[start, end)``.

### `unreconciled_extents(expected: List[Tuple[float, Optional[Tuple[float, float]]]], chunks: Sequence[Mapping[str, Any]]) -> List[Tuple[float, float]]`

Audio extents where the manifest and the listed objects disagree.

An entry on one side only, or a pair with different bounds, says nothing
about audio elsewhere in the recording, so it refuses only the windows it
touches. Unknown ends stay unbounded, as in the window proof.
