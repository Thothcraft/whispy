# `server.v1.local_tasks`

<small>`server/v1/local_tasks.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/local_tasks.py)</small>

File-assisted tasks on an explicitly configured local inference server.

**`_TASK_ROOT`** = `os.getenv('THOTH_TASK_DIR', '/host/Thothcraft/tasks')`

**`_TOOLS_PY`** = `os.getenv('THOTH_TOOLS_PY', '/host/Thothcraft/.venv-tools/bin/python')`

**`_TASKRUN`** = `os.getenv('THOTH_TASKRUN_URL', 'http://172.19.0.1:18900')`

**`_CODE_RE`** = `__import__('re').compile('```python\\n(.*?)```', __import__('re').S)`


## class `TaskInput(BaseModel)`

- **`name`** = `str`
- **`text`** = `str`
- **`path`** = `str`
- **`endpoint`** = `str`

## class `LocalTaskRequest(BaseModel)`

- **`prompt`** = `str`
- **`inputs`** = `list[TaskInput]`

## class `_NoRedirect(HTTPRedirectHandler)` *(internal)*

### `redirect_request(self, req, fp, code, msg, headers, newurl)`

## Functions

### `prepare_task(task: LocalTaskRequest) -> tuple[str, str]`

Validate + create the workdir synchronously so the route can return
task_id immediately; the model work then runs off-request.

### `execute_task(task_id: str, workdir: str, task: LocalTaskRequest, user_id: int = 0) -> dict`

Blocking agent leg — runs off the request path (a codex turn can
take minutes; holding the request open idles the DB transaction).

### `schedule_user_task(user, task)`

### `run_task(task: LocalTaskRequest, user_id: int = 0) -> dict`

### `local_completion(messages: list[dict]) -> tuple[str, str]`

## Internal functions

### `_taskrun(op: str, payload: dict) -> dict`

### `_read_input(item: 'TaskInput') -> str`

Inline text wins; otherwise read the host path — PDFs go through
pdftotext, everything else is read as text. Capped per file.

### `_materialize(task_id: str, prompt: str, inputs: list) -> str`

tasks/<id>/ on the host — prompt, manifest; artifacts join after
execution.

### `_fetch_endpoint_input(workdir: str, user_id: int, item: 'TaskInput') -> str`

Pull an input from a published device file endpoint over the LAN and
stage it under <workdir>/inputs/<name> for the agent. Returns the staged
relative path.

### `_maybe_execute(workdir: str, content: str) -> list`

If the model emitted a ```python block, run it in the task dir so
generated figures/data land next to task.json.

### `_device_context(user_id: int) -> str`

The user's device fleet, so the agent can reach their other machines
without being told about them in the prompt: file-server endpoints the
devices published (name + LAN URL), registered devices (IoT etc.), and
where SSH peers/tools live on the host.

### `_run_agent(task_id: str, workdir: str, task: 'LocalTaskRequest', user_id: int = 0) -> str`

Codex agent pass — tools on, cwd=task workdir. The agent locates
input files itself (host paths stay host-side via the taskrun bridge
description in the prompt), writes code, runs it, iterates.
