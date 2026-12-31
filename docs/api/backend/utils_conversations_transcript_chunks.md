# `utils.conversations.transcript_chunks`

<small>`utils/conversations/transcript_chunks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/transcript_chunks.py)</small>

Build verbatim transcript chunks for vector indexing.

These chunks slice the raw transcript into overlapping windows prefixed with the
conversation date, so semantic search can land on verbatim evidence.

**`CHUNK_WINDOW`** = `8`

**`CHUNK_STRIDE`** = `6`


## Functions

### `build_transcript_chunks(segments: List[Dict[str, Any]], started_at: Optional[Any], window: int = CHUNK_WINDOW, stride: int = CHUNK_STRIDE, people_by_id: Optional[Dict[str, str]] = None, clock: DisplayClock = DisplayClock.utc(), finished_at: Optional[Any] = None) -> List[Dict[str, Any]]`

Return [{'text', 'created_at' (unix ts), 'chunk_index'}] for vector_db upsert.

### `hydrate_chunk_texts(uid: str, rows: List[Dict[str, Any]], clock: Optional[DisplayClock] = None) -> List[Dict[str, Any]]`

Attach verbatim text to chunk references returned by vector search.

## Internal functions

### `_coerce_started_at(raw: Any) -> Optional[datetime]`
