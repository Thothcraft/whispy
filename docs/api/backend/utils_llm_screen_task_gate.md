# `utils.llm.screen_task_gate`

<small>`utils/llm/screen_task_gate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/screen_task_gate.py)</small>

Bounded screen OCR decision through the existing company-paid Jev gateway lane.

**`QUESTION_VERSION`** = `'screen_task_main_pane_review_v1'`

**`QUESTIONS`** = `{'needs_extraction': {'type': 'noul', 'instructions': "Does the open main pane contain a specific unfinished action or q`


## class `ScreenTaskGateDecision`

Decorators: `dataclass(frozen=True)`

- **`should_extract`** = `bool`
- **`outcome`** = `Literal['passed', 'rejected', 'fail_open']`
- **`audit_sample`** = `bool`

## Functions

### `decide_screen_task(state: str, *, audit_draw: float | None = None) -> ScreenTaskGateDecision`

## Internal functions

### `_probability_env(name: str, default: float) -> float`
