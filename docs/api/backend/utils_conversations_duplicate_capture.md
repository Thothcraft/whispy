# `utils.conversations.duplicate_capture`

<small>`utils/conversations/duplicate_capture.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/duplicate_capture.py)</small>

Non-destructive cross-source overlap hints and capture groups at finalization (#3244).

Overlap is evidence of a possible shared meeting, not proof of identical speech.
Keep both transcripts, discard state, and derived work independent. Longer wall
windows are primary; equal windows use the document ID for stable ordering.

A window match is only a proposal. When both captures also share speech
(``shared_speech``), they join one capture group (``database.capture_groups``),
which records their shared event identity. Grouping is metadata only. The
former default-off desktop-call link that pinned the desktop primary was
removed with the 2026-10-18 flag rulings (#22209); meeting identity now reaches
the primary's notes through the members' calendar context and screen frames
(``utils/conversations/capture_group_notes_refresh.py``).

**`MIN_OVERLAP_SECONDS`** = `60.0`

**`MIN_WINDOW_COVERAGE`** = `0.5`

**`CANDIDATE_PAGE_LIMIT`** = `100`

**`MAX_CONTENT_CHECKS`** = `6`


## class `CaptureRecord`

Decorators: `dataclass(frozen=True)`

- **`conversation_id`** = `str`
- **`started_at`** = `datetime`
- **`finished_at`** = `datetime`
- **`source`** = `str`

### `duration_seconds(self) -> float`

`@property`

### `primary_rank(self) -> tuple[float, str]`

`@property`

## Functions

### `capture_record(record: Any, uid: str | None = None) -> CaptureRecord | None`

### `overlap_match(a: CaptureRecord, b: CaptureRecord, *, seconds: float, ratio: float) -> dict | None`

### `link_duplicate_captures(uid: str, conversation: Any) -> None`

Link a completed pair regardless of which device finalized last.

The existing bounded status/finished_at query needs no new Firestore index.
The transaction rechecks both snapshots, including discard, before writing.
A failed optional hint must not prevent the original capture from completing.

## Internal functions

### `_threshold(name: str, default: float, maximum: float = math.inf) -> float`

### `_segments_of(record: Any)`

### `_group_confirmed_captures(uid: str, conversation: Any, candidate: CaptureRecord, matches: list) -> None`

Group window matches that also share speech; never block finalization.

Both transcripts are re-read fresh (the in-memory conversation may predate a
later edit) together with a fingerprint the join transaction re-checks.

### `_record_degraded(to_mode: str = 'keep_both_captures') -> None`
