# `utils.conversations.historical_minimum`

<small>`utils/conversations/historical_minimum.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/historical_minimum.py)</small>

Historical-tier (T1+) rows outside the owner's open: keep the transcript, never generate.

Every automatic trigger that reaches ``process_conversation`` for a historical
row (sync append, enrichment wake, recovery, finalization) stores the row as
completed with its deterministic title, or its existing open-time summary, and
no model, memory, task, app, folder, webhook or notification work. Only
:data:`SUMMARY_TRIGGERS` generate, and those stay summary-only.

**`TERMINAL_NO_DERIVED_EFFECTS_FIELD`** = `'terminal_no_derived_effects'`

**`BLOCKED_REASON`** = `'historical_on_open'`

**`SUMMARY_TRIGGERS`** = `frozenset({ProcessingTrigger.HISTORICAL_OPEN, ProcessingTrigger.USER_REPROCESS, ProcessingTrigger.MERGE, ProcessingTrigg`


## Functions

### `short_circuits(conversation: Any, trigger: ProcessingTrigger) -> bool`

### `payload(uid: str, conversation: Conversation) -> dict[str, Any]`

The model-free persist for an automatic trigger; mutates ``conversation`` to match.

The caller (``process_conversation``, the lifecycle owner) marks the row completed first.
