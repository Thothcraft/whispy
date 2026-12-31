# `utils.conversations.merge_before_processing`

<small>`utils/conversations/merge_before_processing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/merge_before_processing.py)</small>

The pre-notes absorption boundary, shared by live, sync and recovery.

Relevance and paid-budget admission run before this boundary. Loading the merge
worker here avoids a process_conversation <-> smart_merge import cycle.

## Functions

### `before_notes(uid: str, conversation: Any, trigger: ProcessingTrigger, *, finalization_fence: tuple[str, int, int] | None = None) -> None`
