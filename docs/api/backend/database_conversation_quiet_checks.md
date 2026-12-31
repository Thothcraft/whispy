# `database.conversation_quiet_checks`

<small>`database/conversation_quiet_checks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_quiet_checks.py)</small>

Durable quiet checks, separate from processing ownership in the finalization outbox.

A check never changes conversation status or finalization revision. The normal
SERVER_RECOVERY transaction is the only processing admission boundary.

**`QUIET_CHECK_KIND`** = `'listen_quiet_check'`

**`QUIET_CHECK_STATUS`** = `'waiting_quiet'`

**`QUIET_SOURCES`** = `frozenset({'omi', 'phone'})`

**`ARM_OUTCOMES`** = `Counter('listen_quiet_check_arm_total', 'Quiet-check arm attempts by durable outcome', ['outcome'])`

**`ARM_METRICS`** = `{'created': ARM_OUTCOMES.labels(outcome='created'), 'rearmed': ARM_OUTCOMES.labels(outcome='rearmed'), 'reused': ARM_OUT`

**`EMPTY_OUTCOMES`** = `Counter('listen_quiet_check_empty_exit_total', 'Would-be empty exits, including dark observations', ['disposition', 'mod`


## Functions

### `quiet_timeout(value: Any) -> float`

### `quiet_deadline(conversation: dict[str, Any], timeout: Any = 120, *, uid: str = '') -> datetime | None`

### `arm_quiet_check(uid: str, conversation_id: str, timeout: float, *, requires_byok: bool = False, firestore_client: Any = None) -> dict[str, Any] | None`

Create one check per conversation, or move its wake earlier on disconnect.

Arming at session setup also covers a process killed before teardown. An
empty row can own a check while its recording lease is live; only content
can subsequently pass SERVER_RECOVERY admission.

### `quiet_empty_candidate(row: dict[str, Any]) -> bool`

Metadata fence; storage emptiness and lease expiry are separate proofs.

### `evaluate_quiet_check(job_id: str, generation: int, *, firestore_client: Any = None, empty_storage_proof: Any = None) -> dict[str, Any]`

### `ensure_quiet_check_progress(job_id: str, *, firestore_client: Any = None) -> bool`

Repair an overdue obligation after any return or exception, without losing work.

Fresh successor wakes are untouched. A stale delivery must never retire a
newer waiting generation; instead reserve a bounded successor for replay.
Missing or malformed references cannot be evaluated and are retired explicitly.

## Internal functions

### `_now() -> datetime`

### `_client(firestore_client: Any) -> Any`

### `_evaluate_quiet_check(job_id: str, generation: int, *, firestore_client: Any = None, empty_storage_proof: Any = None) -> dict[str, Any]`

Re-read row + lease transactionally; reserve the next wake before returning.

A reconnect/content update only defers this obligation. The fresh lease is
read again in SERVER_RECOVERY admission, closing the evaluate/admit race.
Duplicate workers may observe ready; they cannot admit a second generation.
