# `database.batch_pipeline_conversation_purge_scans`

<small>`database/batch_pipeline_conversation_purge_scans.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_conversation_purge_scans.py)</small>

Sealed owner scans using existing obligation leases and per-member journals.

No new collection or task protocol: ``owner_scan`` lives on the leader's normal
obligation. Only fresh obligations are enrolled; partial legacy runs keep their
cursor and finish independently. Every member's legacy progress stays untouched.
The coalescing kill switch gates enrollment. The workspace release floor excludes
old binaries that cannot fence a re-arm after taking over an expired member.
Switch-off handback retains each member's journal.

**`MAX_MEMBERS`** = `16`

**`ASSOCIATION_CHUNK`** = `100`

**`SWITCH`** = `'CONVERSATION_BATCH_PURGE_COALESCING_ENABLED'`


## class `ScanProgress(jobs.RunProgress)`

One sealed cursor, with ownership re-proved for every member per unit.

### `__init__(self, client: Any, leader: str, scan: dict[str, Any], **kwargs: Any)`

### `check_authority(self) -> None`

### `checkpoint(self, position: dict[str, Any], *, add_segments = None) -> None`

### `add_segments(self, job: str, namespace: str, found: Iterable[str]) -> None`

### `segments(self, namespace: str) -> set[str]`

### `pending_segments(self, namespace: str, limit: int) -> list[str]`

### `segments_done(self, namespace: str, segment_ids: Iterable[str]) -> None`

### `unit(self) -> Iterator[Any]`

`@contextmanager`

### `finish(self, outcome: str) -> bool`

**Internal methods**

### `_owned(self, transaction: Any) -> None`

### `_renew_all(self, transaction: Any) -> None`

## class `_MemberProgress` *(internal)*

### `__init__(self, scan: ScanProgress, job: str)`

### `checkpoint(self, position: dict[str, Any], *, add_segments = None) -> None`

## Functions

### `enabled() -> bool`

### `owner_candidates(uid: str, *, firestore_client: Any = None) -> list[Any]`

Bounded single-field owner lookup; eligibility is re-proved transactionally.

Only a sealed group, not an unbounded owner's entire deletion backlog, is
held in memory. Overflow is served by later deliveries/groups.

### `handback(client: Any, leader: str, epoch: str, token: str) -> bool`

Fence the shared run and release only its still-delegated members.

Journals and legacy progress were never moved, so nothing needs copying.
A member already taken over by an old worker is left to that owner.

### `run_job(job: str, generation: int, *, firestore_client: Any = None, clock: Callable[[], float] = time.monotonic, sleep: Callable[[float], None] = time.sleep, budget_seconds: float = jobs.RUN_BUDGET_SECONDS) -> str`

Existing task consumer entrypoint; incompatible/partial work stays legacy.

## Internal functions

### `_audit_group(kind: str, outcome: str, epoch: str, members: int) -> None`

### `_now() -> datetime`

### `_in_transaction(client: Any, body: Callable[[Any], Any]) -> Any`

### `_ref(client: Any, job: str) -> Any`

### `_arm(row: dict[str, Any]) -> tuple[Any, Any]`

### `_same_arm(row: dict[str, Any], member: dict[str, Any]) -> bool`

### `_delegated(row: dict[str, Any], scan: dict[str, Any], member: dict[str, Any]) -> bool`

### `_read_members(client: Any, transaction: Any, scan: dict[str, Any]) -> dict[str, dict[str, Any]]`

### `_claim(client: Any, job: str, generation: int) -> tuple[str, dict[str, Any] | None]`

### `_resume(client: Any, leader: str, generation: int, observed: dict[str, Any]) -> tuple[str, dict[str, Any] | None]`
