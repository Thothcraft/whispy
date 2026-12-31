# `services.users.agent_vm_account_cleanup`

<small>`services/users/agent_vm_account_cleanup.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/users/agent_vm_account_cleanup.py)</small>

**`_GCE_NAME`** = `re.compile('[a-z](?:[-a-z0-9]{0,61}[a-z0-9])?')`

**`_GCE_NUMERIC_ID`** = `re.compile('[0-9]+')`

**`_AGENT_VM_MIGRATION_ID`** = `re.compile('[0-9a-f]{24}')`

**`_STATE_DISK_ROLE`** = `'state'`

**`_SOURCE_DISK_ROLE`** = `'source'`

**`_DEFAULT_AGENT_VM_ZONE`** = `'us-central1-a'`


## class `_AgentVmMigrationCleanupPlan(TypedDict)` *(internal)*

- **`migration_id`** = `str`
- **`zone`** = `str`
- **`old_vm_name`** = `str`
- **`old_instance_id`** = `str`
- **`candidate_vm_name`** = `str`
- **`candidate_instance_id`** = `str`
- **`state_disk_name`** = `str`
- **`state_disk_id`** = `str`
- **`state_disk_reused`** = `bool`
- **`source_clone_disk_name`** = `str`
- **`source_clone_disk_id`** = `str`
- **`old_is_active_pointer`** = `bool`
- **`old_uses_shared_fence`** = `bool`
- **`candidate_uses_shared_fence`** = `bool`

## Functions

### `delete_agent_vm_for_account(uid: str) -> None`

Delete the owner VM before the Firestore pointer becomes unreachable.

Provisioning rechecks the durable deletion marker before and after GCE
creation, so a create already in flight either loses before insert or
deletes its late-created instance here/on its post-create fence.

## Internal functions

### `_gce_project_id() -> str | None`

### `_journal_required_string(journal: Mapping[str, Any], field: str) -> str`

### `_journal_name(journal: Mapping[str, Any], field: str, *, required: bool = True) -> str`

### `_journal_numeric_id(journal: Mapping[str, Any], field: str, *, required: bool = True) -> str`

### `_migration_reconcile_lease_active(vm: Mapping[str, Any] | None, journals: list[dict[str, Any]], *, now: float | None = None) -> bool`

### `_compute_instance_url(project: str, zone: str, vm_name: str) -> str`

### `_compute_disk_url(project: str, zone: str, disk_name: str) -> str`

### `_compute_resource(client: Any, headers: Mapping[str, str], url: str, resource_kind: str) -> dict[str, Any] | None`

### `_wait_for_compute_operation(client: Any, headers: Mapping[str, str], project: str, zone: str, response: Any, *, required: bool) -> None`

### `_delete_compute_resource(client: Any, headers: Mapping[str, str], project: str, zone: str, url: str) -> None`

### `_delete_current_agent_vm(uid: str, vm: Mapping[str, Any], plans: list[_AgentVmMigrationCleanupPlan], project: str, client: Any, headers: Mapping[str, str], *, legacy_late_cleanup: bool = False) -> None`

### `_owner_disk_label(uid: str) -> str`

### `_is_uid_owned_legacy_vm_name(uid: str, vm_name: str) -> bool`

Recognize every deterministic owner name emitted by prior provisioners.

### `_validate_instance_identity(instance: Mapping[str, Any], *, expected_id: str, migration_id: str, predecessor_id: str | None = None, require_migration_label: bool = True) -> None`

### `_current_vm_instance_id(vm: Mapping[str, Any], plans: list[_AgentVmMigrationCleanupPlan]) -> str`

### `_stored_vm_instance_id(vm: Mapping[str, Any]) -> str`

### `_current_vm_expected_instance_id(vm: Mapping[str, Any], plans: list[_AgentVmMigrationCleanupPlan]) -> str | None`

Return the durable instance fence, leaving only truly legacy VMs unresolved.

### `_validate_current_instance_identity(instance: Mapping[str, Any], *, expected_id: str, owner_label: str) -> None`

### `_provider_numeric_id(resource: Mapping[str, Any], resource_kind: str) -> str`

### `_firestore_auth_token(vm: Mapping[str, Any]) -> str`

### `_metadata_value(instance: Mapping[str, Any], key: str) -> str`

### `_validate_active_pointer_instance_identity(instance: Mapping[str, Any], active_vm: Mapping[str, Any] | None, *, expected_id: str, owner_label: str) -> None`

Fence an active migration resource using the durable Firestore pointer.

The predecessor can be observed between the journal write and the provider
label update. Its migration label is therefore not an identity fence. The
pointer's auth token and provider numeric ID are durable, while the owner
label is optional for legacy resources but never allowed to disagree.

### `_load_legacy_firestore_vm(uid: str, original_vm: Mapping[str, Any], *, vm_name: str, zone: str, provider_id: str) -> Mapping[str, Any]`

Re-read the UID-owned document before adopting a legacy provider resource.

### `_validate_legacy_current_instance_identity(instance: Mapping[str, Any], vm: Mapping[str, Any], *, expected_id: str | None, owner_label: str) -> tuple[str, bool]`

Validate the legacy token/id pair and return (provider ID, already adopted).

### `_validate_disk_identity(disk: Mapping[str, Any], *, expected_id: str, migration_id: str, owner_label: str, role: str, reused_state_disk: bool = False) -> None`

### `_validate_disk_users(disk: Mapping[str, Any], *, zone: str, allowed_vm_names: set[str]) -> None`

### `_shared_migration_instance_keys(journals: list[dict[str, Any]]) -> set[tuple[str, str]]`

### `_load_agent_vm_migration_cleanup_plans(uid: str, journals: list[dict[str, Any]], active_vm: Mapping[str, Any] | None, project: str, client: Any, headers: Mapping[str, str]) -> list[_AgentVmMigrationCleanupPlan]`

### `_cleanup_agent_vm_migration_resources(uid: str, plans: list[_AgentVmMigrationCleanupPlan], project: str, client: Any, headers: Mapping[str, str]) -> None`

### `_delete_agent_vm_for_account_impl(uid: str) -> None`

Delete owner VMs and all identity-fenced migration resources.

Migration journals are read before the user's Firestore subtree is wiped.
Provider resources are validated in a read-only pass first; a mismatch or
incomplete identity raises so the account wipe remains retryable.
