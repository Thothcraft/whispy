# `routers.account_cutover`

<small>`routers/account_cutover.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/account_cutover.py)</small>

Authenticated account-cutover bootstrap/control projection.

## Functions

### `async get_account_cutover_control(request: Request, uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'), x_app_build: Optional[str] = Header(None, alias='X-App-Build'), x_app_version: Optional[str] = Header(None, alias='X-App-Version')) -> AccountCutoverControl`

`@router.get('/control', response_model=AccountCutoverControl)`

Stable authenticated bootstrap projection for bridge clients.

Always reachable for signed-in users, including while product traffic is
fenced for migrating / force-upgrade / stranded states. Does not migrate
any account; absent documents project as legacy. Malformed authoritative
documents fail closed.
