# `thoth.integrations`

<small>`thoth/integrations.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/integrations.py)</small>

Third-party integrations the node mounts into the local workspace.

Google Drive is the first: the user runs ``rclone authorize "drive"`` on
any machine with a browser, pastes the resulting token JSON into the app,
and the node writes an rclone remote, mounts it under ``~/GoogleDrive``,
and keeps it mounted across reboots (the daemon re-ensures on start).

``tasks.root`` can then point inside the mount so codex works directly on
files that sync back to Drive.

**`REMOTE`** = `'gdrive'`

**`_MOUNT_FLAG`** = `'thoth-integrations'`

**`_OAUTH_CLIENT_ID`** = `'202264815644.apps.googleusercontent.com'`

**`_OAUTH_CLIENT_SECRET`** = `'X4Z3ca8xfWDb1Voo-F9a7ZxJ'`

**`OAUTH_REDIRECT_URI`** = `'http://127.0.0.1:53682/'`


## class `DriveManager`

rclone-backed Google Drive mount owned by the node.

- **`_UNIT`** = `'thoth-drive.service'`

### `__init__(self, config) -> None`

### `status(self) -> Dict[str, Any]`

### `authorize(self, token_json: str) -> Dict[str, Any]`

Write the rclone remote from a pasted ``rclone authorize`` token
blob, then mount. The token carries the refresh_token so the mount
renews itself indefinitely.

### `authorize_code(self, code: str) -> Dict[str, Any]`

Exchange a Google auth code — captured by the app's in-app
consent WebView, which redirects to the loopback URI — for the
full token blob, then configure + mount. Keeps the client
secret server-side; clients only ever forward the code.

### `mount(self) -> Dict[str, Any]`

### `unmount(self) -> Dict[str, Any]`

### `ensure_mounted(self) -> None`

Daemon-start hook — re-mount after reboot if it was up before.

### `browse_roots(self) -> List[Path]`

### `allowed(self, path: Path) -> bool`

### `list_dir(self, path: str) -> Dict[str, Any]`

**Internal methods**

### `_rclone() -> Optional[str]`

`@staticmethod`

### `_env(self) -> Dict[str, str]`

### `_unit_path(self) -> Path`

### `_write_unit(self) -> None`

A dedicated user unit owns the mount. Spawning rclone as a
daemon child puts it in thoth.service's cgroup — systemd's
KillMode=control-group then slaughters it on every daemon
restart, leaving a dead mountpoint.

### `_systemd_mount(self) -> bool`

Mount via the user unit; False when systemd isn't available.

### `_run(self, *args: str, timeout: float = 30.0) -> str`

### `_configured(self) -> bool`

### `_mounted(self) -> bool`

### `_tasks_root_inside(self) -> bool`

### `_brief(self) -> Dict[str, Any]`

## Internal functions

### `_default_mount(home: Path) -> Path`
