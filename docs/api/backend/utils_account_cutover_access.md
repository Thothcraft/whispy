# `utils.account_cutover.access`

<small>`utils/account_cutover/access.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/account_cutover/access.py)</small>

HTTP/WS enforcement for account cutover fail-closed product traffic.

**`WS_AUTH_CODE_ACCOUNT_CUTOVER`** = `4006`

**`_ALWAYS_REACHABLE_PREFIXES`** = `('/v1/auth', '/v1/users/delete-account', '/v1/account/cutover', '/v2/desktop/update-policy', '/v1/updates', '/health', '`

**`_MUTATING_METHODS`** = `frozenset({'POST', 'PUT', 'PATCH', 'DELETE'})`


## class `AccountCutoverAccessDenial(Exception)`

### `__init__(self, *, code: str, client_action: AccountCutoverClientAction, detail: Mapping[str, Any])`

## Functions

### `is_cutover_control_path(path: str) -> bool`

### `parse_account_generation_header(headers: Mapping[str, str]) -> Optional[int]`

### `evaluate_account_cutover_access(uid: str, *, method: str, path: str, headers: Mapping[str, str], firestore_client: Any = None, force: bool = False, mutating: Optional[bool] = None) -> None`

Raise AccountCutoverAccessDenial when product traffic must fail closed.

``mutating`` defaults from the HTTP method. Product WebSocket sessions must
pass ``mutating=True`` so generation and legacy-plane rules apply at
admission; WebSockets are long-lived product surfaces, not safe reads.

### `enforce_account_cutover_http_access(uid: str, *, method: str, path: str, headers: Mapping[str, str], firestore_client: Any = None) -> None`

### `enforce_account_cutover_ws_access(uid: str, *, path: str, headers: Mapping[str, str], firestore_client: Any = None) -> None`

### `should_skip_background_account_mutation(uid: str, *, firestore_client: Any = None) -> bool`

True when enforcement is on and queued work must not mutate this account.

Fail closed on malformed cutover documents. This is a worker admission
check, not a write-transaction fence.

### `async enforce_account_cutover_http_access_async(uid: str, *, method: str, path: str, headers: Mapping[str, str]) -> None`

## Internal functions

### `_headers_get(headers: Mapping[str, str], name: str) -> Optional[str]`

### `_deny_generation_mismatch(record: AccountCutoverRecord, *, client_generation: Optional[int]) -> None`
