# `database.account_deletion_operational_holds`

<small>`database/account_deletion_operational_holds.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/account_deletion_operational_holds.py)</small>

Release only operator-proven operational holds during an account wipe.

An untagged GCS temporary hold is not deletion authority. Legacy preservation
campaigns must supply a reviewed, exact-generation plan on the server-owned
deletion marker. Legal holds, retention, and unknown metadata remain protected.

**`OPERATIONAL_HOLD_RELEASE_PLAN_MAX_OBJECTS`** = `20000`

**`OPERATIONAL_HOLD_RELEASE_PLAN_SHARDS`** = `'operational_hold_release_plan_shards'`

**`_HASH_PREFIX_LAYOUT`** = `'sha256-prefix-v1'`

**`PRESERVATION_LEDGER_SHA256`** = `{'source-index.sqlite': '03dae01244eb564f758d804511c3e3467bf58b0d6144d8ce0265916d835bdc56', 'final-audit.sqlite': '6a453`


## class `OperationalStorageHoldBlocked(RuntimeError)`

A hold cannot be proved operational and authorized for this wipe.

## Functions

### `assert_no_protected_object_hold(blob: Any) -> None`

Custom legal markers protect unheld and unapproved generations too.

### `delete_owner_bucket_prefix(bucket: Any, prefix: str, *, real_gcs: bool, account_deletion_uid: str | None = None) -> int`

Purge and verify owner generations, honoring approved operational holds.

### `plan_digest(plan: dict[str, Any]) -> str`

### `object_digest(name: str) -> str`

### `validate_release_plan(uid: str, approval: Any) -> dict[str, Any]`

### `shard_release_approval(uid: str, approval: Any) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]`

### `release_operational_hold_for_account_deletion(uid: str, blob: Any, *, firestore_client: Any | None = None) -> None`

CAS-release one approved generation and retain a content-free receipt.

The account worker already owns the destructive gate. A pending receipt
precedes the PATCH; a retry reconciles an ambiguous success without ever
granting approval for a replacement generation or metageneration.

## Internal functions

### `_validate_release_header(uid: str, approval: Any) -> dict[str, Any]`

### `_validate_release_objects(objects: Any) -> TypeGuard[list[dict[str, Any]]]`

### `_read_release_objects(uid: str, marker_ref: Any, approval: Any, prefix: str) -> list[dict[str, Any]]`
