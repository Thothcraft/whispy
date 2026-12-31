# `database.account_deletion_transitions`

<small>`database/account_deletion_transitions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/account_deletion_transitions.py)</small>

Account-deletion state transitions and deletion-scoped resource reads.

## Functions

### `read_agent_vm_migration_journals(uid: str) -> list[dict[str, Any]]`

Read migration journals before deleting the user's Firestore subtree.

The journal is the durable source of truth for provider resources created
during an Agent VM migration.  Callers must validate each returned record
against the provider before issuing destructive requests.

### `mark_wipe_completed(transaction, doc_ref, *, operation_id: str) -> bool`

`@transactional`

### `record_late_agent_vm_cleanup(transaction, doc_ref, vm_name: str, zone: str, expected_instance_id: str | None = None, *, operation_id: str) -> bool`

`@transactional`

### `adopt_legacy_late_agent_vm_cleanup(transaction, doc_ref, vm_name: str, zone: str, expected_instance_id: str) -> bool`

`@transactional`

Add a provider identity fence to an exact pre-fence cleanup record.
