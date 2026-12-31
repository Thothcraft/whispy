# `utils.conversations.relevance_io`

<small>`utils/conversations/relevance_io.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/relevance_io.py)</small>

The I/O side of the relevance step: lookups, the model-withheld path, and recording.

``relevance.py`` stays pure (policy and tiers); this module holds what touches
Firestore or metrics, so ``process_conversation`` only wires them together.

**`NEIGHBOR_CANDIDATE_LIMIT`** = `10`


## Functions

### `adjacent_conversation(uid: str, conversation: Any, conversation_id: Optional[str], *, require_complete: bool = False) -> Optional[Neighbor]`

A kept conversation this one would have joined had capture not split it (fail-open).

### `occasion_retention(uid: str, conversation: Any, conversation_id: Optional[str] = None) -> Optional[str]`

Prove isolation before admitting a standalone discard; metadata only.

Another kept member must support recorded-time ownership, before or after
this clip attaches. A singleton created by this clip cannot prove its own
relevance. Lookup failure keeps content, never proves isolation.

### `rules_only_relevance(uid: str, conversation: Any, trigger: ProcessingTrigger, user_kept: bool, calendar_retains: Callable[[], bool]) -> RelevanceDecision`

The relevance step where the plan withholds the model (free-tier desktop).

The rules cost nothing, so capture that stores without enrichment is still
assessed; anything they cannot settle is kept. Any wake-word match skips the
rules entirely, the conservative reading of the model path's trusted marker.

### `short_clip_relevance(uid: str, conversation: Any, trigger: ProcessingTrigger, calendar_retains: Callable[[str, Any, Any], bool]) -> RelevanceDecision`

The floor spares a short clip paid notes; it must not stand "Thank you" up as a Home row.

### `record_decision(decision: RelevanceDecision) -> None`

### `apply_relevance(conversation: Any, payload: dict[str, Any], decision: RelevanceDecision) -> None`

Stamp a decision onto an in-memory conversation and its persist payload.

### `emit_recorded_decision(uid: str, conversation_id: str, decision: RelevanceDecision) -> None`

Enqueue one content-free event after a final decision is successfully stored.

The shared PostHog helper uses the SDK's background capture queue. Optional
analytics must never fail conversation processing, even if capture raises.
