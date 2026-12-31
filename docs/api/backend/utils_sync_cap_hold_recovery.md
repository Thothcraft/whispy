# `utils.sync.cap_hold_recovery`

<small>`utils/sync/cap_hold_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/cap_hold_recovery.py)</small>

Bounded held-audio recovery from the existing locked-content request path.

The async coordinator borrows leaf workers. Audio stays held until transcription,
content persistence and idempotent usage settlement succeed, including silence.

**`RECONCILIATION_COOLDOWN_SECONDS`** = `1800`


## Functions

### `register_backlog_runner(runner: Callable[[str], Awaitable[bool | None]]) -> None`

### `async recovery_skip(uid: str, row: dict) -> HeldRecoverySkipOutcome | None`

Why this hold is out of recovery scope, or None when it is selected.

### `async selected_for_recovery(uid: str, row: dict) -> bool`

### `async finish_handoff(uid: str, snapshot: Any, row: dict[str, Any] | None = None) -> bool`

Release the reservation and erase the audio once batch content is durably completed.

Until then this hold is the only copy outside the staged batch object, which the batch
bucket may expire by age. Unprojected or unreadable: keep the audio and let a later sweep
retry. Erasing twice is harmless (missing objects are skipped; the row is deleted or purged).

### `async recover_selected(uid: str, snapshot: Any) -> bool`

One explicitly selected manifest, retaining existing claim/receipt fences.

### `async recover(uid: str) -> None`

## Internal functions

### `_stored(value: Any) -> Any`

### `_response(receipts: dict) -> dict`

### `async _save(uid: str, snapshot: Any, row: dict, updates: dict) -> bool`

### `_new_dispatch_allowed(uid: str, lane: str, backfill: bool = False) -> bool`

Rechecked before every new provider request, so a lapse between pieces stops spend.

### `async _recover_row(uid: str, snapshot: Any, row: dict[str, Any]) -> bool`

### `_settle_and_erase(uid: str, snapshot: Any, row: dict) -> None`

### `async _scope(uid: str, row: dict) -> tuple[str | None, HeldRecoverySkipOutcome | None]`

(original dispatch lane, None) when in recovery scope, else (None, why it is not).

Recovery scope = execution admission plus main's optional recovery cohort (#22991),
for an owner on an active paid plan. Free holds stay held on every lane.

### `async _selected_lane(uid: str, row: dict) -> str | None`

The hold's original dispatch lane when this owner and lane are in recovery scope, else None.

### `async _handoff_paced(uid: str, snapshot: Any, row: dict) -> bool`

The legacy recovery pacing budget, spent once per batch hand-off attempt.

Draining moves held recovery from ``_recover_row`` (paced per piece) to batch admission, which
had no pacing at all. A whole hold is charged at most one full bucket: a hold larger than the
burst would otherwise be refused as oversized on every sweep and never recover.
