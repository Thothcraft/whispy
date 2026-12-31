# `routers.developer_segments`

<small>`routers/developer_segments.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/developer_segments.py)</small>

Bounded continuation intake for the developer router's from-segments endpoint.

Chunks are encrypted and create-only by (deterministic conversation, index).
A retry can finish assembly after a crash; the existing conversation admission
claim owns processing, so concurrent final requests cannot create two rows.

**`CONTINUATION_FLAG_KEY`** = `'CLIENTS_FROM_SEGMENTS_CHUNKS_MODE'`

**`CONTINUATION_PERCENT_ENV`** = `'CLIENTS_FROM_SEGMENTS_CHUNKS_MODE_SERVE_PERCENT'`

**`CONTINUATION_DIGESTS_ENV`** = `'CLIENTS_FROM_SEGMENTS_CHUNKS_MODE_SERVE_UID_SHA256S'`

**`STAGING_TTL`** = `timedelta(days=7)`

**`SHADOW`** = `Counter('omi_clients_refactor_shadow_total', 'L5 bounded shadow comparisons', ['check', 'outcome'])`


## class `ContinuationFields(BaseModel)`

- **`chunk_index`** = `int | None`
- **`chunk_count`** = `int | None`
- **`capture_key`** = `CaptureKey | None`
- **`capture_segment_ranges`** = `list[FrameRange] | None`

### `validate_continuation(self)`

`@model_validator(mode='after')`

## Functions

### `observe(check: str, outcome: str) -> None`

### `stage_chunk(uid: str, conversation_id: str, request: CreateConversationFromTranscriptRequest, *, firestore_client: Any = None) -> dict[str, Any] | None`

Return the assembled payload only when all indices are durable.

No query/index is needed. Point reads are bounded by chunk_count. Direct
children of users/{owner} remain visible to recursive account erasure even
before a conversation exists. Transactions fence deletion and replay.

### `continuation(uid: str, request: CreateConversationFromTranscriptRequest, conversation_id: str, ingest: Callable[[CreateConversationFromTranscriptRequest], Any], response: Callable[..., Any]) -> Any`

### `admit_segments(uid: str, request: CreateConversationFromTranscriptRequest, response: Callable[..., Any]) -> tuple[CreateConversationFromTranscriptRequest, Any]`

Only exact whole-segment frame proofs can suppress transcript text.

Partial overlap cannot be split safely without word/frame alignment. Fail
closed into retained custody in serving mode; shadow always keeps old input.
