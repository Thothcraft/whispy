# `thoth.files`

<small>`thoth/files.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/files.py)</small>

Sandboxed file roots for the app's browse-all Files page.

Named roots — ``shared`` (a drop zone under the node home), ``tasks``
(the task store's working root so codex jobs can consume uploads),
``captures`` (ring-buffered capture manifests), and ``drive`` (the
rclone Google Drive mount when linked). Every operation resolves the
requested path and refuses escapes outside the owning root.

## class `FileHub`

### `__init__(self, daemon) -> None`

### `roots(self) -> List[Dict[str, Any]]`

### `list(self, root_id: str, rel: str) -> Dict[str, Any]`

### `read(self, root_id: str, rel: str) -> Path`

### `write(self, root_id: str, rel: str, data: bytes) -> Dict[str, Any]`

### `mkdir(self, root_id: str, rel: str) -> Dict[str, Any]`

### `delete(self, root_id: str, rel: str, recursive: bool = False) -> Dict[str, Any]`

### `copy_within(self, root_id: str, src_rel: str, dst_rel: str) -> Dict[str, Any]`

**Internal methods**

### `_root(self, root_id: str) -> Path`

### `_resolve(self, root_id: str, rel: str, must_exist: bool = False) -> Path`

## Functions

### `describe_error(exc: Exception) -> tuple[int, Dict[str, Any]]`

## Internal functions

### `_home(conf) -> Path`
