# `server.thoth.tasks`

<small>`server/thoth/tasks.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/tasks.py)</small>

Task graphs: templated, verifiable, controllable owner tasks.

A task is a DAG of steps expanded from a template; ``template`` steps embed
another template as a sub-graph. Every step verifies its own result before it
is marked done. Owners can pause, resume, stop, augment (add notes/prompts),
answer questions and approve gates while a task runs; agent steps may stop to
ASK for something only the owner can provide (a key, a login, a choice).

**`HOME`** = `os.getenv('THOTH_HOST_HOME', '/home/gad')`

**`TASKS_HOST`** = `HOME + '/Thothcraft/tasks'`

**`TASKS_LOCAL`** = `'/host/Thothcraft/tasks'`

**`MAPS`** = `((HOME + '/Desktop/marking', '/host/Thothcraft/marking'), (HOME + '/Thothcraft', '/host/Thothcraft'), (HOME + '/Download`

**`FINAL`** = `('done', 'failed', 'cancelled')`

**`ASK_RULE`** = `"If you need something only the owner can provide (a credential, a login, a choice between real alternatives), stop and `

**`TEMPLATES`** = `{'browser.brief': {'title': 'Save a research brief', 'summary': 'Summarize text explicitly shared by the Chrome companio`

**`PLAN_SCHEMA`** = `{'type': 'object', 'properties': {'template': {'type': 'string', 'enum': list(TEMPLATES)}, 'title': {'type': 'string'}, `

**`COMPOSE_SCHEMA`** = `{'type': 'object', 'properties': {'title': {'type': 'string'}, 'blocks': {'type': 'array', 'items': {'type': 'object', '`


## class `Host`

Host filesystem/commands for the containerised brain: mapped volumes
first, the host task runner (taskrun) for everything else.

### `__init__(self, task_id)`

### `read(self, path)`

### `size(self, path)`

### `write(self, path, data)`

### `run(self, cmd, cwd)`

**Internal methods**

### `_exec(self, code, name = 'step.py')`

## class `Interrupt(Exception)`

## class `Engine`

### `__init__(self, runtime)`

### `task(self, task_id, full = True)`

### `list(self, limit = 30)`

### `local_runs(self, limit = 20)`

Legacy /v1/local-tasks runs (task.json dirs, statuses in the runs
table) flattened into the task shape so every client sees one queue.

### `notify(self, task_id, title, body, level = 'info')`

### `recover(self)`

### `create(self, template, params, title = None, source = 'desktop', autostart = True, blocks = None)`

### `start(self, task_id)`

### `control(self, task_id, action, text = '', step = None, approve = None)`

### `integration_ready(self, service)`

### `async close(self)`

**Internal methods**

### `_set_task(self, task_id, **fields)`

### `_set_step(self, task_id, step_id, **fields)`

### `_poke(self, task_id)`

### `_merge_params(self, task_id, task, text)`

### `_interrupt(self, task_id, reason)`

### `_cancel_agent()`

`@staticmethod`

### `async _drive(self, task_id)`

### `async _run(self, task, step)`

### `async _agent(self, task, step, host)`

### `async _watch(self, task_id, step_id, url)`

### `_verify(self, spec, host)`

### `_drive_upload(self, spec, host, drive)`

### `_city_decision(self, spec, host)`

### `_drive_download(self, spec, host, drive)`

### `_contains(haystack, needle)`

`@staticmethod`

### `_docs_create(self, spec, host, drive)`

### `_docs_update(self, spec, host, drive)`

### `_rows(value)`

`@staticmethod`

### `_sheets_create(self, spec, host, drive)`

### `_sheets_update(self, spec, host, drive)`

## Functions

### `fill(value, params)`

### `expand(name, params, prefix = '', needs = (), depth = 0)`

Flatten a template graph. Embedded templates inherit the outer step's
dependencies; steps depending on an embedded template wait for all of it.

### `resolve(path)`

### `text_arg(host, value)`

### `plan(text)`

Map a casual request onto a template graph with the local reasoning model.

### `to_mermaid(task)`

Render a task's step graph as mermaid source.

### `plan_blocks(text)`

Route a chat message: conversational reply or an approval-gated task graph.
