# `utils.task_intelligence.chat_first_eligibility`

<small>`utils/task_intelligence/chat_first_eligibility.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/chat_first_eligibility.py)</small>

Fail-closed, reusable server authority for universal Chat-first access.

## class `ChatFirstEligibility`

Fresh server-side capability resolution for one authenticated account.

Decorators: `dataclass(frozen=True)`

- **`enabled`** = `bool`
- **`account_generation`** = `int | None`

## Functions

### `resolve_task_intelligence_for_user(*, uid: str, workflow_mode: TaskWorkflowMode | str, account_generation: int = 0) -> TaskIntelligenceRolloutDecision`

Universal task-intelligence decision: every authenticated account is entitled.

### `resolve_chat_first_eligibility(uid: str, *, load_control: Callable[[str], TaskWorkflowControl] = task_control_db.get_task_workflow_control, resolve_rollout: Callable[..., TaskIntelligenceRolloutDecision] = resolve_task_intelligence_for_user) -> ChatFirstEligibility`

Resolve the generation-bound universal capability without fallback state.

This is intentionally the only reusable server authority for chat-first
ingress. Callers must invoke it before touching feature-specific stores,
metrics, or providers. Any task-control failure fails closed.
