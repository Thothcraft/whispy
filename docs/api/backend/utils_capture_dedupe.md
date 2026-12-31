# `utils.capture.dedupe`

<small>`utils/capture/dedupe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/capture/dedupe.py)</small>

One speaker-independent decision for bridge donors and incoming sync chunks.

Frame receipts qualify lexical drops; same-scope retries require exact text.
For unpositioned speech, text is a fallback: an
unambiguous conversation-wide clock estimate only narrows the search, and a
near-identical line must still occupy the same two-second window. Speaker labels
are never evidence that two pieces of speech are the same or different.

**`FLAG`** = `'CAPTURE_COVERAGE_MODE'`

**`MAX_SEGMENTS`** = `4096`

**`MAX_TOKENS`** = `256`

**`MAX_CHARS`** = `4096`

**`CLOCK_SEARCH_SECONDS`** = `90`

**`MATCH_SECONDS`** = `2`


## Functions

### `dedupe_segments(existing: list[dict], incoming: list[dict], *, incoming_row: dict, reference_row: dict, conversation_rows: Sequence[dict] = (), proof = capture_covered_indices) -> list[dict]`

Keep input objects intact so assignment can acknowledge exact input indices.

### `choose_segments(uid: str, path: str, existing: list[dict], incoming: list[dict], legacy: list[dict], **kwargs) -> list[dict]`

## Internal functions

### `_tokens(segment: dict) -> tuple[str, ...]`

### `_span(segment: dict) -> tuple[float, float] | None`

### `_windows(segments: list[dict]) -> list[dict]`

### `_offset(windows: list[dict], reference: list[dict]) -> float`

Estimate once from unique anchors across the whole stored conversation.

### `_similar(left: tuple[str, ...], right: tuple[str, ...]) -> bool`

### `_reference_segments(rows: Sequence[dict], reference_row: dict, incoming: list[dict]) -> list[dict]`
