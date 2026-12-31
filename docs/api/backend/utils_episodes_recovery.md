# `utils.episodes.recovery`

<small>`utils/episodes/recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/recovery.py)</small>

Pure construction and consumption identities for recovered WAL moments.

## Functions

### `receipt_namespace(conversation_id: str) -> str`

Separate content revisions from the legacy unplaced-ID receipt window.

### `content_receipts(segments: Sequence[Mapping[str, Any]]) -> set[str]`

### `select_segments(segments: Sequence[Mapping[str, Any]], consumed: set[str], consumed_content: set[str], applied_until: float, *, recovered: bool) -> tuple[list[Mapping[str, Any]], set[str], set[str]]`

### `segment_end(segment: Mapping[str, Any]) -> float`

### `uncovered_segments(moment: MomentInput, episode: Mapping[str, Any] | None)`

A parallel device adds later speech without replaying the original capture.

Attachment persists the overlap span before adding membership; both recovery and
finalization must honor it. Unplaced speech and crossing segments remain
eligible because their text cannot safely be split at the overlap boundary.

### `segment_start(segment: Mapping[str, Any]) -> float`

### `receipt_id(segment: Mapping[str, Any]) -> str`

A revision/slice receipt, independent of the episode's placed cursor.

### `segment_batches(segments: Sequence[Mapping[str, Any]]) -> Iterator[list[dict[str, Any]]]`

Keep all recovered words inside the moment renderer's 6000-character budget.

Stable per-segment slices keep receipts independent of batch boundaries.
Head/tail truncation must never mark unseen middle speech as consumed.

### `moments(conversation_id: str, row: Mapping[str, Any], *, now: datetime, calendar_identity: str | None) -> Iterator[MomentInput]`
