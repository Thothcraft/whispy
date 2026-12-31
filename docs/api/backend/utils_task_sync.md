# `utils.task_sync`

<small>`utils/task_sync.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_sync.py)</small>

**`_AUTO_SYNC_ERROR`** = `'Auto-sync failed'`

**`_PROVIDER_NOT_SENT`** = `frozenset({'no_access_token', 'token_refresh_failed', 'no_workspace', 'no_list', 'unsupported', 'not_sent'})`


## class `_CloudAttempt` *(internal)*

Candidate-only record of one cloud create. Absent on the public batch path.

### `__init__(self, on_provider_attempt: Optional[Callable[[str], bool]] = None) -> None`

### `note(self, outcome: str, external_task_id: Optional[str] = None) -> None`

### `begin_provider(self, app_key: str) -> bool`

Remember the app key and let the caller persist it before the POST.

## Functions

### `async auto_sync_action_item(uid: str, action_item: Dict[str, Any], skip_apple_reminders: bool = False) -> Dict[str, Any]`

Auto-sync a single action item to user's default integration.

Args:
    uid: User ID
    action_item: Dict containing at minimum 'id' and 'description'
    skip_apple_reminders: If True, skip Apple Reminders sync (app handles it directly)

Returns:
    dict: {"synced": bool, "platform": str, "external_task_id": str, "error": str}

### `async auto_sync_action_item_with_outcome(uid: str, action_item: Dict[str, Any], skip_apple_reminders: bool = False, *, on_provider_attempt: Optional[Callable[[str], bool]] = None) -> tuple[Dict[str, Any], str, Optional[str]]`

`@observe_action_export`

Run auto-sync and report the provider attempt without changing the public dict.

The dict is the origin/main ``auto_sync_action_item`` result. The outcome and
recorded provider id are for candidate integration dispatch only. A failed
export-marker write stays ``in_doubt`` and still carries the provider id,
which the public error dict does not. ``on_provider_attempt`` runs with the
app key immediately before a cloud create so the outbox can store
``export_platform``.

### `async auto_sync_action_items_batch(uid: str, action_items: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

`@observe_action_export`

Batch sync multiple action items. For Apple Reminders, sends a single
silent push with all items to avoid iOS throttling.

Args:
    uid: User ID
    action_items: List of action item dicts, each containing at minimum 'id' and 'description'

Returns:
    list: Results for each action item

## Internal functions

### `_provider_attempt_outcome(result: Dict[str, Any]) -> str`

### `_external_task_id(result: Dict[str, Any]) -> Optional[str]`

### `async _sync_to_cloud_service(uid: str, app_key: str, integration: Dict[str, Any], action_item: Dict[str, Any], *, attempt: Optional[_CloudAttempt] = None) -> Dict[str, Any]`

Create task in external service using shared task integration ops.

The returned dict matches the public auto-sync contract. Exceptions propagate
so a batch can keep the per-item ``Auto-sync failed`` result. ``attempt`` is
set only by the candidate dispatch path.

### `async _sync_to_apple_reminders(uid: str, action_items: List[Dict[str, Any]]) -> Dict[str, Any]`

Mark items as sync_requested and send a single silent push for Apple Reminders.
