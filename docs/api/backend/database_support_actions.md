# `database.support_actions`

<small>`database/support_actions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/support_actions.py)</small>

Audit trail for support operator commands: ``support_actions/{action_id}``.

Every ``scripts/support/ops.py`` command, read or write, records one document
before it touches customer data and finishes it afterwards. The document holds
the ticket, the human who asked (``actor``), the agent or operator identity
that ran it, the command, a digest of its arguments, digests of the state it
changed, and the outcome. It never holds customer content: results are stored
as a digest plus a short content-free summary supplied by the command.

**`SUPPORT_ACTIONS_COLLECTION`** = `'support_actions'`

**`SUPPORT_ACTION_SCHEMA_VERSION`** = `'support_action.v1'`

**`_SUMMARY_MAX_KEYS`** = `32`


## class `SupportActionError(RuntimeError)`

The audit record could not be written, so the command must not run.

## class `ActionContext`

Who is acting, for which ticket, and why. Required on every command.

Decorators: `dataclass(frozen=True)`

- **`ticket`** = `str`
- **`actor`** = `str`
- **`reason`** = `str`
- **`agent`** = `str`
- **`apply`** = `bool`
- **`principal`** = `str | None`

### `__post_init__(self) -> None`

## class `ActionRecord`

Mutable handle a command fills in while it runs.

Decorators: `dataclass`

- **`action_id`** = `str`
- **`summary`** = `dict[str, Any]`
- **`before_digest`** = `str | None`
- **`after_digest`** = `str | None`

## Functions

### `digest(value: Any) -> str`

Stable SHA-256 of a JSON-serializable value (sorted keys, str fallback).

### `record_action(ctx: ActionContext, command: str, args: dict[str, Any], *, firestore_client: Any | None = None, now: Callable[[], datetime] = lambda: datetime.now(timezone.utc)) -> Iterator[ActionRecord]`

`@contextmanager`

Write a ``started`` audit document, run the body, then finish it.

A failure to write the starting document aborts before the body runs. The
finishing write records ``succeeded`` or ``failed`` with the error type.

## Internal functions

### `_content_free_summary(summary: dict[str, Any]) -> dict[str, Any]`

### `_collection(firestore_client: Any | None) -> Any`
