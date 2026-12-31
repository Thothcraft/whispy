# `utils.conversations.sync_hold_completion`

<small>`utils/conversations/sync_hold_completion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/sync_hold_completion.py)</small>

Explicit processing satisfies an outstanding sync hold without another paid run.

**`EXPLICIT`** = `frozenset({ProcessingTrigger.CLIENT_FINALIZE, ProcessingTrigger.BACKLOG_CHOICE, ProcessingTrigger.FIRST_OPEN, Processing`


## Functions

### `complete_explicit(uid: str, conversation: Any, trigger: ProcessingTrigger) -> None`

### `defer_held_budget_denial() -> None`
