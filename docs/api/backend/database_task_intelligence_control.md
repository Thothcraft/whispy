# `database.task_intelligence_control`

<small>`database/task_intelligence_control.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/task_intelligence_control.py)</small>

Firestore persistence for per-user task workflow migration controls.

**`CONTROL_COLLECTION`** = `'task_intelligence_control'`

**`CONTROL_DOCUMENT`** = `'state'`

**`_SMOKE_FIXTURE_CONTROL`** = `TaskWorkflowControl(workflow_mode=TaskWorkflowMode.read, account_generation=0)`


## class `DevelopmentSmokeFixtureConflictError(RuntimeError)`

The code-owned smoke fixture will not replace an existing control document.

## Functions

### `get_task_workflow_control(uid: str, *, firestore_client = None) -> TaskWorkflowControl`

### `set_task_workflow_control(uid: str, control: TaskWorkflowControl) -> None`

### `ensure_development_smoke_fixture(uid: str, *, stage: str | None = None) -> bool`

Create the dev fixture control once, without replacing any existing state.

## Internal functions

### `_control_ref(uid: str, *, firestore_client = None)`
