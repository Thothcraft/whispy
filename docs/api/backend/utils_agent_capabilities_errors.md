# `utils.agent_capabilities.errors`

<small>`utils/agent_capabilities/errors.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/errors.py)</small>

Stable non-content error contracts for guarded owner mutations.

**`TRANSCRIPT_EDIT_HTTP_ERRORS`** = `{'not_found': (404, 'Conversation not found'), 'locked': (402, 'Unlimited Plan Required to access this conversation.'), `

**`CONFLICT_CODES`** = `{'Dream memory changed': 'agent_memory_changed', 'Dream task changed': 'agent_task_changed', 'Dream task generation chan`

**`SCHEMA_MESSAGES`** = `frozenset({'An edit requires a nonblank reason', 'Only memory supersession may carry effective_from', 'A merge needs a d`


## class `AgentRecordUnavailable(RuntimeError)`

An owner record is temporarily hidden; Review must leave it retryable.

## class `ToolError(ValueError)`

### `__init__(self, code, *, field = None, ref = None, expected = None, retryable = True)`

## Functions

### `schema_feedback(row)`

### `rejection_code(error)`

### `actionable(error)`
