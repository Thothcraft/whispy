# `database.account_cutover`

<small>`database/account_cutover.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/account_cutover.py)</small>

Firestore persistence for whole-account cutover control documents.

**`CONTROL_COLLECTION`** = `'account_cutover'`

**`CONTROL_DOCUMENT`** = `'state'`

**`CUTOVER_IDLE_TTL_SECONDS`** = `60`

**`_BEGIN_CACHE_WRITE`** = `"\nredis.call('SET', KEYS[1], ARGV[1], 'NX')\nredis.call('INCR', KEYS[1])\nredis.call('INCR', KEYS[2])\nredis.call('DEL'`

**`_END_CACHE_WRITE`** = `"\nredis.call('INCR', KEYS[1])\nredis.call('DECR', KEYS[2])\nredis.call('DEL', KEYS[3])\nreturn 1\n"`

**`_READ_CACHE_EPOCH`** = `"\nif (redis.call('GET', KEYS[2]) or '0') ~= '0' then return false end\nredis.call('SET', KEYS[1], ARGV[1], 'NX')\nretur`

**`_PUBLISH_IDLE`** = `"\nif (redis.call('GET', KEYS[2]) or '0') ~= '0' then return 0 end\nif redis.call('GET', KEYS[1]) ~= ARGV[1] then return`


## class `AccountCutoverConcurrencyError(RuntimeError)`

Raised when a CAS write loses a generation/token race, or CAS is unsupported.

### `__init__(self, message: str = 'cutover concurrency conflict', *, code: str = 'cutover_concurrency_conflict')`

## Functions

### `cutover_cache_epoch(uid: str) -> str | None`

Capture before the doc read; Redis loss/in-flight writes disable caching.

### `publish_cutover_idle(uid: str, epoch: str | None) -> bool`

Atomically refuse a late cache write if a state write crossed the read.

### `default_legacy_record(uid: str) -> AccountCutoverRecord`

### `get_account_cutover_record(uid: str, *, firestore_client: Any = None, transaction: Any = None) -> AccountCutoverRecord`

Return the persisted cutover record, or an implicit legacy default.

Missing documents remain legacy-compatible. Existing but malformed documents
fail closed via ``MalformedDocError`` — they must not silently project as
legacy and reopen product traffic. Embedded ``uid`` must match the path uid.

### `set_account_cutover_record(uid: str, record: AccountCutoverRecord, *, firestore_client: Any = None) -> None`

### `get_account_cutover_record_optional(uid: str, *, firestore_client: Any = None) -> Optional[AccountCutoverRecord]`

Return None when no document exists (distinct from default legacy).

Malformed existing documents fail closed rather than returning None.

### `cas_set_account_cutover_record(uid: str, record: AccountCutoverRecord, *, expected_account_generation: int, expected_checkpoint_token: Optional[str] = None, require_existing: bool = False, firestore_client: Any = None) -> AccountCutoverRecord`

Persist ``record`` only when generation (and optional token) still match.

Prefers a Firestore transaction when available. Clients that expose a process
lock (hermetic StrictFirestore) serialize the read/CAS/write under that lock.
Clients with neither primitive explicitly refuse concurrent mutation.

## Internal functions

### `_cache_keys(uid: str) -> tuple[str, str, str]`

### `_cutover_cache_write(uid: str)`

`@contextmanager`

### `_control_ref(uid: str, *, firestore_client: Any = None)`

### `_snapshot_document_path(snapshot: Any, *, uid: str) -> str`

### `_parse_bound_record(uid: str, snapshot: Any) -> AccountCutoverRecord`

Parse an authoritative cutover doc and bind embedded uid to the path uid.

### `_read_current_generation_and_token(uid: str, snapshot: Any, *, require_existing: bool) -> tuple[int, Optional[str]]`

### `_assert_cas_matches(*, current_generation: int, current_token: Optional[str], expected_account_generation: int, expected_checkpoint_token: Optional[str], document_exists: bool) -> None`

### `_write_document(doc_ref: Any, payload: dict[str, object]) -> None`
