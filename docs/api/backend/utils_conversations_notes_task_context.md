# `utils.conversations.notes_task_context`

<small>`utils/conversations/notes_task_context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/notes_task_context.py)</small>

Bounded related-task input for conversation notes and deduplication.

## Functions

### `fetch_dedup_candidates_for_query(uid: str, query: str, conversation: Any = None) -> List[Dict[str, Any]]`

## Internal functions

### `_dedup_excluded_conversation_ids(conversation: Any) -> set`

The conversation's own id plus any merge-source ids. Items from these
conversations must never be dedup candidates: on reprocess/merge they are
this conversation's previous items — the LLM would suppress re-extracting
them, and the save step then deletes them, silently losing the tasks.
