# `utils.memory.learned_today`

<small>`utils/memory/learned_today.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/learned_today.py)</small>

Deterministic "memories learned today" selection for the daily summary.

The daily summary already carries `knowledge_nuggets`, which are LLM prose with
no memory identity: a client cannot vote on them, correct them, or show what
Omi actually stored. This module picks the real memories the day produced so a
shell can render a native review card.

The selection is a pure filter/sort over the canonical read path
(`MemoryService.read`) — no model call, no new query surface, and no second
memory authority. Review state is deliberately **not** captured here: clients
read `user_review`/`edited` live from the memory so a vote on one device shows
on the other.

**`MEMORIES_LEARNED_LIMIT`** = `3`

**`MEMORIES_LEARNED_SCAN_LIMIT`** = `200`

**`MEMORIES_LEARNED_SCAN_PAGES`** = `3`


## class `_MemoryRank` *(internal)*

Named sortable key for deterministic review-card ordering.

Decorators: `dataclass(frozen=True, order=True)`

- **`capture_confidence`** = `float`
- **`veracity`** = `float`
- **`created_timestamp`** = `float`
- **`memory_id`** = `str`

## Functions

### `select_memories_learned(memories: Iterable['MemoryDB'], *, conversation_ids: Sequence[str], window_start: Optional[datetime] = None, window_end: Optional[datetime] = None, limit: int = MEMORIES_LEARNED_LIMIT) -> List[LearnedMemoryRef]`

Pure selection over an already-read memory page.

### `memories_learned_for_summary(uid: str, *, conversation_ids: Sequence[str], window_start: Optional[datetime] = None, window_end: Optional[datetime] = None, limit: int = MEMORIES_LEARNED_LIMIT, read_memories: Optional[MemoryReader] = None, scan_limit: int = MEMORIES_LEARNED_SCAN_LIMIT, scan_pages: int = MEMORIES_LEARNED_SCAN_PAGES) -> List[LearnedMemoryRef]`

Read a bounded newest-first window and select the day's review items.

The window is at most ``scan_pages`` pages and stops at the first short page,
so the common user costs exactly one read and no user costs an unbounded scan.

Never raises: the daily summary is the product, and a memory-read failure
must degrade to "no card", not to "no summary".

### `memories_learned_payload(uid: str, conversations: Sequence[Any], window_start: Optional[datetime] = None, window_end: Optional[datetime] = None) -> List[dict[str, Any]]`

Stored projection of the day's review items for a summary being generated.

Both senders — the scheduled job and the /daily-summary-settings/test route —
build the card from what the generator returns, so both must select through
this one helper. The read lives here rather than inside
``generate_comprehensive_daily_summary``: that module is the LLM summary
builder, and giving it a memory dependency would put a Firestore read behind
every caller and every test of it.

### `memory_review_card_block(summary_id: str, *, date: str, memories_learned: Sequence[Any]) -> Optional[dict[str, Any]]`

Build the `memoryReviewCard` chat content block, or None when empty.

Accepts either `LearnedMemoryRef` objects or the stored dict projection so
both the generator and the router can call it.

## Internal functions

### `_aware(value: Optional[datetime]) -> Optional[datetime]`

### `_is_eligible(memory: 'MemoryDB') -> bool`

Exclude every state the review card must never show.

`MemoryService.read` already drops tombstoned, superseded, hidden, archived
and restricted rows by service policy. These checks are the product-level
exclusions on top of that, and they also hold for a caller that injects a
narrower reader.

### `_from_day(memory: 'MemoryDB', *, conversation_ids: frozenset[str], start: Optional[datetime], end: Optional[datetime]) -> bool`

Attribute a memory to the day the summary was built from.

Primary rule: the memory points at one of the conversations the summary was
generated from. Fallback (a memory with no conversation evidence, e.g. a
manual capture): its `created_at` falls inside the summary's local-day
window. A memory that points at a conversation *outside* the summarised set
is deliberately excluded — it belongs to another day's card.

### `_conversation_evidence(memory: 'MemoryDB') -> frozenset[str]`

Every conversation this memory carries evidence from.

### `_rank(memory: 'MemoryDB') -> _MemoryRank`

Highest capture_confidence, then veracity, then newest, then stable id.

### `_report_read_failure(error: BaseException) -> None`

Fail-open: the day still gets a summary, just no review card.

That is a correctness change, so it is reported rather than swallowed. Every
way of reaching the memory stack is covered, the lazy import included: a
failure there used to propagate and cost the whole recap.
