# `utils.task_intelligence.conversation_capture_policy`

<small>`utils/task_intelligence/conversation_capture_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/conversation_capture_policy.py)</small>

Pure action-item capture scoring for conversation extraction.

This module is deliberately free of database and persistence imports so production
capture and hermetic evaluation use one supported policy boundary.

**`_ACCEPTED_EXPLICIT_VERDICTS`** = `frozenset({'task_command', 'memory_command'})`


## class `WakeWordCaptureGate`

Decorators: `dataclass(frozen=True)`

- **`matched_segment_ids`** = `frozenset[str]`
- **`adjudication`** = `WakeWordAdjudication`

## class `ActionItemCapturePolicyEvaluation`

Decorators: `dataclass(frozen=True)`

- **`signals`** = `BackendCaptureSignals`
- **`policy`** = `CapturePolicyResult`

## Functions

### `capture_signals_for_action_item(action_item: Any, wake_word_gate: WakeWordCaptureGate | None = None) -> BackendCaptureSignals`

Translate one extracted action item into the shared capture-policy signals.

### `evaluate_action_item_capture_policy(action_item: Any, wake_word_gate: WakeWordCaptureGate | None = None) -> ActionItemCapturePolicyEvaluation`

Score one extracted item through the exact production signal and policy path.

## Internal functions

### `_concrete_deliverable(action_item: Any) -> bool`

Fail closed: only treat as concrete when extraction supplies an explicit True.
