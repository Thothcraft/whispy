# `server.remote_desktop`

<small>`server/remote_desktop.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/remote_desktop.py)</small>

Owner-scoped WebRTC signaling for the consented graphical-session host.

No video or clipboard is retained; SDP and the last optional agent screenshot
are bounded, in-memory leases. A single viewer owns remote input at a time.

**`LEASE`** = `25.0`

**`MAX_FRAME`** = `2 * 1024 * 1024`


## class `Description(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`type`** = `Literal['offer', 'answer']`
- **`sdp`** = `str`

## class `Input(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`kind`** = `Literal['move', 'button', 'key', 'wheel']`
- **`x`** = `float | None`
- **`y`** = `float | None`
- **`code`** = `int | None`
- **`down`** = `bool | None`
- **`dx`** = `int`
- **`dy`** = `int`

## class `HostConfig(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`control`** = `bool`
- **`agent`** = `bool`

## class `Control(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`enabled`** = `bool`

## class `Answer(Description)`

- **`session_id`** = `str`

## class `Viewer`

Decorators: `dataclass`

- **`id`** = `str`
- **`offer`** = `dict`
- **`expires`** = `float`
- **`answer`** = `dict | None`
- **`controlling`** = `bool`
- **`control_epoch`** = `int`

## class `Host`

Decorators: `dataclass`

- **`secret`** = `str`
- **`expires`** = `float`
- **`control`** = `bool`
- **`agent`** = `bool`
- **`viewer`** = `Viewer | None`
- **`frame`** = `bytes | None`
- **`frame_time`** = `float`
- **`commands`** = `list[dict]`
- **`authority`** = `int`

## class `Broker`

### `__init__(self, clock = time.monotonic)`

### `host(self, owner: int) -> Host | None`

### `verified(self, owner: int, secret: str) -> Host`

### `require(self, owner: int) -> Host`

### `viewer(self, owner: int, sid: str) -> Viewer`

### `register(self, owner: int, config: HostConfig) -> dict`

### `status(self, owner: int) -> dict`

### `connect(self, owner: int, offer: Description) -> dict`

### `poll(self, owner: int, secret: str) -> dict`

### `answer(self, owner: int, secret: str, answer: Answer)`

### `read(self, owner: int, sid: str) -> dict`

### `control_viewer(self, owner: int, sid: str, enabled: bool)`

### `disconnect(self, owner: int, sid: str)`

### `unregister(self, owner: int, secret: str)`

### `frame(self, owner: int, secret: str, data: bytes)`

### `snapshot(self, owner: int) -> bytes`

### `agent_observation(self, owner: int)`

### `agent_batch(self, owner: int, commands: list[Input], authority = None)`

### `clear_agent(self, owner: int, authority)`

### `agent_input(self, owner: int, command: Input)`

## Functions

### `ice_servers()`

`@router.get('/ice')`

### `status(user = Depends(get_current_user))`

`@router.get('/status')`

### `host_register(config: HostConfig, user = Depends(get_current_user))`

`@router.post('/host')`

### `host_poll(x_thoth_host: str = Header(max_length=128), user = Depends(get_current_user))`

`@router.get('/host')`

### `host_stop(x_thoth_host: str = Header(max_length=128), user = Depends(get_current_user))`

`@router.delete('/host', status_code=204)`

### `host_answer(answer: Answer, x_thoth_host: str = Header(max_length=128), user = Depends(get_current_user))`

`@router.post('/host/answer', status_code=204)`

### `viewer_connect(offer: Description, user = Depends(get_current_user))`

`@router.post('/viewer')`

### `viewer_read(sid: str, user = Depends(get_current_user))`

`@router.get('/viewer/{sid}')`

### `viewer_control(sid: str, control: Control, user = Depends(get_current_user))`

`@router.post('/viewer/{sid}/control')`

### `viewer_disconnect(sid: str, user = Depends(get_current_user))`

`@router.delete('/viewer/{sid}', status_code=204)`

### `async host_frame(request: Request, x_thoth_host: str = Header(max_length=128), user = Depends(get_current_user))`

`@router.post('/host/frame', status_code=204)`

### `snapshot(user = Depends(get_current_user))`

`@router.get('/agent/snapshot')`

### `agent_input(command: Input, user = Depends(get_current_user))`

`@router.post('/agent/input', status_code=202)`
