# `utils.llm.notes_observability`

<small>`utils/llm/notes_observability.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_observability.py)</small>

Content-free note receipts and a shared deadline for episode repairs.

## class `NotesRun`

### `__init__(self, arm: str)`

### `configure_episode(self, settings)`

### `remaining(self, budget: float) -> float`

### `invoke(self, model: Any, messages: Any) -> Any`

### `instrument(self, model)`

### `emit(self)`

## Functions

### `current_run() -> NotesRun | None`

### `observe_notes(fn)`
