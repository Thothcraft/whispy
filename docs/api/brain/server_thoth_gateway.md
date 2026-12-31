# `server.thoth.gateway`

<small>`server/thoth/gateway.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/gateway.py)</small>

## class `Delegate(BaseModel)`

- **`prompt`** = `str`
- **`plugin`** = `Literal['coding', 'timeline', 'files', 'interests', 'embeddings']`
- **`source`** = `str`
- **`run_id`** = `str`

## class `Observation(BaseModel)`

- **`id`** = `str`
- **`source`** = `str`
- **`kind`** = `Literal['page', 'note', 'file', 'watch', 'vision', 'event']`
- **`content`** = `str`
- **`significant`** = `bool`

## class `Interrupt(BaseModel)`

- **`turn_id`** = `str | None`

## class `VoiceOpen(BaseModel)`

- **`source`** = `str`

## class `Speak(BaseModel)`

- **`text`** = `str`

## class `TaskCreate(BaseModel)`

- **`template`** = `str | None`
- **`params`** = `dict[str, str]`
- **`text`** = `str | None`
- **`title`** = `str | None`
- **`source`** = `str`
- **`autostart`** = `bool`
- **`blocks`** = `list[dict] | None`

## class `TaskControl(BaseModel)`

- **`action`** = `Literal['pause', 'resume', 'stop', 'retry', 'augment', 'answer', 'approve', 'launch', 'modify']`
- **`text`** = `str`
- **`step`** = `str | None`
- **`approve`** = `bool | None`

## class `ChatRequest(BaseModel)`

- **`text`** = `str`
- **`source`** = `str`
- **`autostart`** = `bool`

## class `GoogleCode(BaseModel)`

- **`code`** = `str`

## Functions

### `authorized(user, scope)`

### `permission(scope)`

### `async workspace(body: companion.Client, response: Response, rt = owner)`

`@router.post('/companion')`

### `async state(rt = read)`

`@router.get('/state')`

### `async configure(body: Persona, rt = owner)`

`@router.put('/persona')`

### `async interests(rt = read)`

`@router.get('/interests')`

### `async runs(rt = read)`

`@router.get('/runs')`

### `async delegate(body: Delegate, rt = permission('thoth:delegate'))`

`@router.post('/runs')`

### `async observe(body: Observation, rt = permission('thoth:observe'))`

`@router.post('/observations')`

### `async submit(body: Turn, rt = chat)`

`@router.post('/turns')`

### `async events(request: Request, after: int = Query(0, ge=0), turn_id: str | None = None, poll: bool = False, last_event_id: int | None = Header(None), rt = read)`

`@router.get('/events')`

### `async interrupt(body: Interrupt, rt = chat)`

`@router.post('/interrupt')`

### `async open_voice(body: VoiceOpen, rt = chat)`

`@router.post('/voice/session')`

### `async audio(ws: WebSocket)`

`@router.websocket('/voice/stream')`

### `async transcript(request: Request, rt = chat)`

`@router.post('/voice/transcribe')`

### `async speech(body: Speak, rt = chat)`

`@router.post('/voice/synthesize')`

### `async templates(rt = read)`

`@router.get('/templates')`

### `async tasks(rt = read)`

`@router.get('/tasks')`

### `async create_task(body: TaskCreate, rt = permission('thoth:delegate'))`

`@router.post('/tasks')`

### `async chat(body: ChatRequest, rt = permission('thoth:delegate'))`

`@router.post('/chat')`

### `async get_task(task_id: str, rt = read)`

`@router.get('/tasks/{task_id}')`

### `async control_task(task_id: str, body: TaskControl, rt = permission('thoth:delegate'))`

`@router.post('/tasks/{task_id}/control')`

### `async integrations(rt = read)`

`@router.get('/integrations')`

### `async google_start(rt = owner)`

`@router.post('/integrations/google/start')`

### `async google_code(body: GoogleCode, rt = owner)`

`@router.post('/integrations/google/code')`
