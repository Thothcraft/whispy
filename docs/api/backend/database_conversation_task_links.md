# `database.conversation_task_links`

<small>`database/conversation_task_links.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_task_links.py)</small>

Task membership reads against canonical action_items, never summary suggestions.

No new projection, counter, migration or task writer. Completed/manual tasks
count; deleted tasks and rejected Candidates do not. Callers own presentation.

## Functions

### `linked_task_presence(uid: str, ids: List[str], *, budget: ListReadBudget, firestore_client: Any = None) -> Dict[str, bool]`

Read only membership/deletion metadata, within the caller's deadline.

### `visible_task_presence(uid: str, ids: List[str], *, budget: ListReadBudget, firestore_client: Any = None) -> Dict[str, bool]`

Unknown, foreign, deleted and locked parents never disclose task presence.

### `browse_candidate_page(uid: str, filters: TaskConversationPageRequest, *, after: Optional[str], scope: str, budget: ListReadBudget, firestore_client: Any = None) -> tuple[List[tuple[str, Optional[dict]]], bool]`

One bounded raw page. Every snapshot advances, including hidden rows.
