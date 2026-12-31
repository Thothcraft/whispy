# `database.firestore_read_origin`

<small>`database/firestore_read_origin.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/firestore_read_origin.py)</small>

Bounded, best-effort read attribution. Labels never contain request paths or IDs.

Use ``with read_origin('job:daily_summary')`` or the same expression as a
sync/async function decorator. Names are registered on first recording, with a
process-wide cap. Pass source-code constants, never user-derived job names.

**`MAX_ORIGINS`** = `400`

**`FIRESTORE_ORIGIN_LABEL_OVERFLOW`** = `_origin_label_overflow_counter()`

**`_JOB_NAME`** = `re.compile('^(job|task):[A-Za-z_][A-Za-z0-9_.:-]{0,119}$')`

**`_TASK_FAMILIES`** = `('transcript_import', 'migrate_memories', 'migrate_persona_accounts', 'fair_use_classifier', 'sync_fair_use_classifier',`

**`_F`** = `TypeVar('_F', bound=Callable[..., Any])`

**`_SCOPE_ORIGIN_CACHE`** = `'_omi_firestore_read_origin'`


## class `read_origin(ContextDecorator)`

Scoped constant job/task origin; safe for concurrent decorator invocations.

### `__init__(self, name: str)`

### `__enter__(self) -> 'read_origin'`

### `__exit__(self, *exc: object) -> Literal[False]`

### `__call__(self, func: _F) -> _F`

**Internal methods**

### `_recreate_cm(self) -> 'read_origin'`

## Functions

### `current_read_origin() -> str`

Resolve Starlette's route only at recording time, after routing ran.

### `bind_read_scope(scope: Any)`

Middleware-only binding; retains the live scope for lazy route resolution.

### `reset_read_scope(token: Any) -> None`

### `background_task_read_origin(name: str) -> read_origin`

Strip known runtime identifier suffixes without changing the task's name.

## Internal functions

### `_origin_label_overflow_counter() -> Counter`

### `_bounded_origin(label: str) -> str`
