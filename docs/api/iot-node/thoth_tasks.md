# `thoth.tasks`

<small>`thoth/tasks.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/tasks.py)</small>

Task folders on the node (FR-TASK-*): goal → run → outputs.

Each task is a directory under the configured root (``tasks.root``,
default ``~/ThothTasks`` — the user points a mounted drive or bisync
target at it):

    <task_id>/
      task.json            manifest {id, title, goal, route, status, created_at}
      inputs/              user-selected files + editable configs
      code/                generated/runnable code and scripts
      outputs/             reports, figures, files produced by runs
      runs/<iso>.log       run log
      runs/<iso>.json      run record {route, status, started, ended, exit}

Execution routes:
  - ``codex`` — ``codex exec`` (config ``tasks.codex_bin`` or PATH) with
    the task dir as working directory.
  - ``local`` — one-shot local-LLM completion via ``AIServices.chat``;
    the reply is written to ``outputs/report.md``.

Runs execute on a background thread; ``runs/*.json`` records status so
clients can poll ``GET /api/v1/tasks/<id>``.

**`SUBDIRS`** = `('inputs', 'outputs', 'code', 'runs')`

**`_TASK_JSON`** = `'task.json'`

**`_CHAT_JSONL`** = `'chat.jsonl'`

**`_RUN_TIMEOUT_S`** = `1800`

**`_CHAT_TIMEOUT_S`** = `600`


## class `TaskStore`

### `__init__(self, root_getter: Callable[[], str], config: Callable[[], Dict[str, Any]], ai: Any = None)`

### `root(self) -> Path`

### `set_root(self, root: str) -> str`

Relocate the task root (mounted drive, sync target…).

The directory is created if absent and probed for writability so a
typo or unmounted drive fails loudly instead of at first task use.

### `create(self, title: str, goal: str, route: str = 'auto') -> Dict[str, Any]`

### `list(self) -> List[Dict[str, Any]]`

### `get(self, task_id: str) -> Optional[Dict[str, Any]]`

### `put_input(self, task_id: str, name: str, data: bytes) -> Dict[str, Any]`

### `list_files(self, task_id: str, sub: str) -> List[Dict[str, Any]]`

### `read_file(self, task_id: str, rel: str) -> Optional[bytes]`

### `run(self, task_id: str) -> Dict[str, Any]`

### `cancel(self, task_id: str) -> Dict[str, Any]`

### `chat_log(self, task_id: str, limit: int = 200) -> List[Dict[str, Any]]`

### `chat(self, task_id: str, text: str, route: Optional[str] = None) -> Dict[str, Any]`

Shell-like turn inside the task folder — the user message is
recorded, then codex (or the local LLM) acts in the task dir and
its reply is recorded. Files created by codex appear under
code/outputs and are listed back to the client.

**Internal methods**

### `_dir(self, task_id: str) -> Path`

### `_read(self, task_id: str) -> Optional[Dict[str, Any]]`

### `_write(self, task_id: str, manifest: Dict[str, Any]) -> None`

### `_resolve_route(self, route: str) -> str`

### `_codex_bin(self) -> Optional[str]`

### `_finish(self, task_id: str, stamp: str, rec: Dict[str, Any]) -> None`

### `_run_thread(self, task_id: str, m: Dict[str, Any], rec: Dict[str, Any], stamp: str) -> None`

### `_run_codex(self, task_id: str, m: Dict[str, Any], rec: Dict[str, Any], log_path: Path) -> None`

### `_run_local(self, task_id: str, m: Dict[str, Any], rec: Dict[str, Any], log_path: Path) -> None`

### `_chat_path(self, task_id: str) -> Path`

### `_chat_append(self, task_id: str, role: str, text: str, **extra) -> Dict[str, Any]`

### `_tree_summary(self, task_id: str) -> str`

### `_chat_codex(self, task_id: str, m: Dict[str, Any], text: str) -> Dict[str, Any]`

### `_chat_local(self, task_id: str, m: Dict[str, Any], text: str) -> Dict[str, Any]`

### `_extract_files(self, task_id: str, text: str) -> int`

Local-LLM replies can carry ```path:name``` fenced blocks —
write them into the task folder (shell-like file creation).

## Internal functions

### `_safe_id(value: str) -> str`
