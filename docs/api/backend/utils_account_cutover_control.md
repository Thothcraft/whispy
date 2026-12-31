# `utils.account_cutover.control`

<small>`utils/account_cutover/control.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/account_cutover/control.py)</small>

Build the authenticated account-cutover control projection.

## Functions

### `parse_client_build(raw: Optional[str]) -> Optional[int]`

### `minimum_builds_projection(overrides: Optional[Mapping[str, int]] = None) -> tuple[PlatformMinimumBuild, ...]`

### `resolve_client_action(*, record: AccountCutoverRecord, platform: Optional[str], client_build: Optional[int], minimum_builds: Optional[Mapping[str, int]] = None) -> AccountCutoverClientAction`

### `product_traffic_allowed(*, record: AccountCutoverRecord, client_action: AccountCutoverClientAction) -> bool`

### `build_account_cutover_control(record: AccountCutoverRecord, *, platform: Optional[str] = None, client_build: Optional[int] = None, x_app_build: Optional[str] = None, x_app_version: Optional[str] = None, minimum_builds: Optional[Mapping[str, int]] = None) -> AccountCutoverControl`

Project persisted cutover state into the stable client control contract.
