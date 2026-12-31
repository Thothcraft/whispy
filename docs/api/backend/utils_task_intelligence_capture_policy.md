# `utils.task_intelligence.capture_policy`

<small>`utils/task_intelligence/capture_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/capture_policy.py)</small>

Deterministic shared capture policy used by every extraction surface.

INVARIANT I1: an automatically extracted task is NEVER written to the user's
task list. Every capture outcome that would create work is a proposal the user
must explicitly accept ("Add to Tasks"). There is deliberately no outcome here
meaning "write a task now" — surfaces that carry a real user gesture (manual
create, chat/MCP tool invocation, the developer API) do not run this policy.

**`MINIMUM_CAPTURE_CONFIDENCE`** = `0.8`


## class `CapturePolicyResult`

Decorators: `dataclass(frozen=True)`

- **`outcome`** = `str`
- **`interruption`** = `str`

## Functions

### `run_capture_policy(signals: dict[str, Any]) -> CapturePolicyResult`

## Internal functions

### `_capture_confidence(signals: dict[str, Any]) -> float`

### `_ownership_confidence(signals: dict[str, Any]) -> float`

### `_meets_user_capture_floor(signals: dict[str, Any]) -> bool`
