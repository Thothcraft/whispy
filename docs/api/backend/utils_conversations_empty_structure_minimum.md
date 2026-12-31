# `utils.conversations.empty_structure_minimum`

<small>`utils/conversations/empty_structure_minimum.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/empty_structure_minimum.py)</small>

Recovery with no enriched structure completes a kept, plain conversation on the deterministic minimum.

Narrower than the typed refusal it replaces: only a kept, decoded, non-empty plain
conversation whose stored structure is replaceable. Every other case keeps the
refusal, preserving the stored content and owner edits.

## Functions

### `recovery_minimum_would_drop_metadata(conversation: Conversation | CreateConversation) -> bool`

Protect owner edits, the Home preview, and non-default structured metadata.

### `apply_empty_structure_minimum(uid: str, trigger: ProcessingTrigger, conversation: Any, structured: Structured, discarded: bool, decisions: list[Any], app_id: Optional[str], recovery_transcript_decoded: bool, recovery_minimum_fallback: bool, final_attempt: bool = True) -> tuple[Structured, bool]`

Return ``(structured, applied)``; ``applied`` means the minimum replaced the empty structure.

## Internal functions

### `_eligible(*, uid: str, trigger: ProcessingTrigger, conversation: Any, structured: Structured, discarded: bool, decisions: list[Any], app_id: Optional[str], recovery_transcript_decoded: bool, recovery_minimum_fallback: bool, final_attempt: bool) -> bool`
