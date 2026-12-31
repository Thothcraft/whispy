# `server.endpoints.node_ws`

<small>`server/endpoints/node_ws.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/node_ws.py)</small>

Node↔Brain channel — plans/CONTRACT.md §2–§4.

One outbound-from-node WebSocket per device at ``WS /v1/node/ws`` carries
request/response frames (portal→node command tunnel) plus node→Brain push
frames (``event``/``room_changed``/``metadata``). REST fallback endpoints
exist for nodes that cannot hold a socket and for clients polling the
notification feed.

    WS   /v1/node/ws?device_id&token       node side connects here
    POST /v1/nodes/{id}/api                REST→WS relay (single choke point)
    GET/PUT /v1/nodes/{id}/room            cached room doc / write-through
    POST /v1/events                        node posts trigger/room/metadata
    GET  /v1/events?device_id=&limit=      portal/mobile poll
    POST /v1/usage                         record an api_usage row
    GET  /v1/usage?device_id=              usage rows for the caller

Frames (contract §2)::

    → {"type":"api_request","id":"<uuid>","method":"GET",
       "path":"/api/v1/metadata","body":null}
    ← {"type":"api_response","id":"<uuid>","status":200,"body":{...}}
       (binary replies use "body_b64" + "content_type" instead)
    ← {"type":"event","kind":"trigger_fired","data":{...}}
    ← {"type":"room_changed","data":{room/v1 doc}}
    ← {"type":"metadata","data":{...}}
    ← {"type":"observation_batch","id":"<batch>","items":[observation/v1]}
       (observation-contract-v1 §2 — items land in ContextEvidence,
       idempotent on obs:<observation_id>)

**`NODE_API_TIMEOUT_S`** = `float(os.getenv('NODE_API_TIMEOUT_S', '30'))`

**`DEVICE_ONLINE_TIMEOUT_SECONDS`** = `max(30, int(os.getenv('DEVICE_ONLINE_TIMEOUT_SECONDS', '90')))`

**`USAGE_KINDS`** = `{'prediction', 'deploy', 'capture', 'automation', 'actuate'}`

**`USAGE_SOURCES`** = `{'api', 'portal', 'dashboard', 'mobile'}`

**`RELAY_MAX_CT_BYTES`** = `int(os.getenv('RELAY_MAX_CT_BYTES', str(1024 * 1024 * 4 // 3 + 16)))`

**`STRICT_RELAY`** = `os.getenv('PRIVACY_STRICT_RELAY', '0') == '1'`

**`_OBSERVATION_BATCH_MAX`** = `500`

**`_OBS_SCHEMA_RE`** = `re.compile('^[a-z0-9_]+(\\.[a-z0-9_]+)*\\.v\\d+$')`

**`_OCC_TRUE_LABELS`** = `{'occupied', 'presence', 'present', 'person', 'person_present'}`

**`_OCC_FALSE_LABELS`** = `{'empty', 'unoccupied', 'vacant', 'absent', 'none', 'no_presence', 'no_person'}`

**`_RELAY_READ_METHODS`** = `{'GET', 'HEAD', 'OPTIONS'}`


## class `_NodeConn` *(internal)*

One live node socket + its in-flight api_request futures.

### `__init__(self, websocket: WebSocket)`

### `async send(self, frame: Dict[str, Any]) -> None`

## class `NodeWSManager`

In-memory ``{device_uuid → _NodeConn}`` map.

Single-process Brain deployments hold the tunnel here; horizontal
scaling would swap this for a shared broker (documented TODO).

### `__init__(self) -> None`

### `register(self, device_id: str, conn: _NodeConn) -> None`

### `unregister(self, device_id: str, conn: _NodeConn) -> None`

### `get(self, device_id: str) -> Optional[_NodeConn]`

### `online(self, device_id: str) -> bool`

### `async request(self, device_id: str, method: str, path: str, body: Any = None, timeout: float = NODE_API_TIMEOUT_S) -> Optional[Dict[str, Any]]`

Send an api_request frame and await its api_response.

Returns the node's response frame, ``None`` when the node has no
tunnel, and raises ``asyncio.TimeoutError`` on a hung request.

### `async relay(self, device_id: str, cid: str, ct: str, timeout: float = NODE_API_TIMEOUT_S) -> Optional[Dict[str, Any]]`

Forward an opaque sealed envelope and await the sealed reply.

Brain never inspects or stores ``ct`` (privacy-first relay).

## class `NodeApiRequest(BaseModel)`

- **`method`** = `str`
- **`path`** = `str`
- **`body`** = `Any`

## class `RelayIn(BaseModel)`

- **`cid`** = `str`
- **`ct`** = `str`

## class `NotifyIn(BaseModel)`

- **`title`** = `str`
- **`ct`** = `str`

## class `EventIn(BaseModel)`

- **`device_id`** = `Optional[str]`
- **`kind`** = `str`
- **`data`** = `Any`
- **`ts`** = `Optional[float]`
- **`event_id`** = `Optional[str]`

## class `UsageIn(BaseModel)`

- **`device_id`** = `Optional[str]`
- **`source`** = `str`
- **`kind`** = `str`
- **`model_id`** = `Optional[str]`
- **`latency_ms`** = `Optional[float]`
- **`tokens`** = `Optional[int]`
- **`meta`** = `Optional[Dict[str, Any]]`
- **`ts`** = `Optional[float]`

## class `CalibrationIn(BaseModel)`

- **`doc`** = `Dict[str, Any]`

## Functions

### `ingest_observation_batch(db: Session, user_id: int, device_uuid: str, frame: Dict[str, Any]) -> Dict[str, Any]`

Map an ``observation_batch`` frame onto ContextEvidence rows.

observation/v1 (node contract doc): every item becomes one evidence
row keyed ``external_id="obs:<observation_id>"`` — redelivery after a
reconnect collapses on the unique constraint instead of duplicating.
Unknown schemas are still stored (consumers ignore what they do not
read); malformed items are counted and skipped, never fatal.

Returns a small receipt: ``{stored, deduplicated, rejected}``.

### `async node_ws(websocket: WebSocket, device_id: str = Query(''), token: str = Query(''))`

`@router.websocket('/node/ws')`

The node's outbound tunnel. Auth happens before accept so a bad
credential gets a clean WS close instead of an ambiguous HTTP error.

### `async node_api_relay(device_id: str, request: NodeApiRequest, raw: Request, current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/nodes/{device_id}/api')`

Forward ``{method,path,body}`` to the node over its tunnel and return
the node's status + body verbatim — portal/mobile's single choke point.

### `async e2e_relay(device_id: str, body: RelayIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/relay/{device_id}')`

Forward a sealed box to the owner's Room1 and return its sealed reply.

Only the owner may relay; payloads are neither logged nor persisted —
the usage row records size and latency only.

### `async sealed_notify(body: NotifyIn, request: Request, db: Session = Depends(get_db))`

`@router.post('/notify', status_code=201)`

Room1 asks Brain to notify its owner. Content is sealed to the
owner's clients; Brain stores only a generic title + ciphertext.

### `async get_node_room(device_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/nodes/{device_id}/room')`

### `async list_account_node_rooms(raw: Request, db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/rooms')`

Read cached node room layouts belonging to the caller's account.

Both portal users and paired devices may read the account's layouts. A
device credential is scoped to its registered account, so a node can
render another owned node's room without gaining write access to it.

### `async put_node_room(device_id: str, room: Dict[str, Any] = Body(...), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.put('/nodes/{device_id}/room')`

Write-through: relay ``PUT /api/v1/room`` to the authoritative node;
the cache updates only after the node accepts.

### `async post_event(request: EventIn, raw: Request, db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/events', status_code=201)`

Node-side REST fallback for event delivery (the WS frame is primary).

Device JWTs are bound to their own device; user credentials may post
for any owned device (used by tests and future producers).

### `async list_events(device_id: Optional[str] = Query(None), limit: int = Query(50, ge=1, le=500), since: Optional[str] = Query(None, description='event id (int) or epoch ts (float) — strict >'), since_ts: Optional[float] = Query(None), kind: Optional[str] = Query(None), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/events')`

### `async stream_events(request: Request, limit: int = Query(50, ge=1, le=200), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> StreamingResponse`

`@router.get('/events/stream')`

Server-sent event feed — live NodeEvent fan-out via the process
event bus plus ``Last-Event-ID`` replay for dropped connections.
``notification`` kind events are what the app's local-notification
bridge listens for.

### `async post_usage(request: UsageIn, raw: Request, db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/usage', status_code=201)`

### `async put_calibration(label: str, request: CalibrationIn, raw: Request, db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.put('/calibrations/{label}', status_code=200)`

Upsert one labeled descriptor baseline (``calibration/v1`` doc).

Nodes push these after a user-labeled capture (``sleep``,
``empty_room``, …); the context builder merges them into
``reference.user_calibrations`` so agents compare live windows
against measured baselines. Device JWTs write only their own
device's rows; user credentials may write any owned device.

### `async list_calibrations(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/calibrations')`

### `async delete_calibration(label: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/calibrations/{label}')`

### `async list_usage(device_id: Optional[str] = Query(None), kind: Optional[str] = Query(None), source: Optional[str] = Query(None), limit: int = Query(200, ge=1, le=2000), since_ts: Optional[float] = Query(None), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/usage')`

## Internal functions

### `_mark_online(device_uuid: str, online: bool) -> None`

### `_touch_seen(device_uuid: str) -> None`

### `async _presence_keepalive(device_uuid: str, conn: '_NodeConn') -> None`

Refresh ``last_seen`` while the tunnel is up.

WS-level pings never surface as frames, so an idle (but connected)
node's ``last_seen`` would age past DEVICE_ONLINE_TIMEOUT_SECONDS and
the stale-device jobs would mark a live node offline.

### `_write_event(user_id: int, device_uuid: str, kind: str, data: Any, ts: Optional[float] = None, external_id: Optional[str] = None) -> Dict[str, Any]`

Insert one node_event row; idempotent on (user, device, external_id).

### `_apply_node_state(db: Session, user_id: int, value: Any, ts: float) -> None`

A node estimator transition (``context.state.v1``) lands as a
first-class ``ContextState`` — the evidence row is the audit trail,
the state is what rules and the agent read. Contract §4/§8.

Runs *after* the evidence batch commits — ``apply_state`` manages
its own transaction, so failures here can only lose the state apply
itself, never sibling evidence rows.

### `_ingest_observation_frame(user_id: int, device_uuid: str, frame: Dict[str, Any]) -> Optional[Dict[str, Any]]`

Session wrapper for the WS loop — never lets ingest break the
node channel. Returns the ingest receipt (``stored``/``deduplicated``/
``rejected``) so the socket can ack the batch after Brain has
actually committed it, or ``None`` when ingest failed outright.

### `_apply_prediction_context(user_id: int, device_uuid: str, data: Any) -> None`

Project a node ``prediction`` event into the context store.

Normalized context (CONTRACT §5): every model output reduces to a
``ContextState`` keyed ``prediction`` per device whose value is the
label string. A changed value emits a ``ContextEvent`` and the
automation engine evaluates the user's rules — so
``empty → occupied`` needs nothing but a ``when: {key: "prediction",
equals: "occupied"}`` rule. Non-dict payloads and errors degrade to
a logged no-op; prediction events must never break the node channel.

### `_cache_room(user_id: int, device_uuid: str, doc: Dict[str, Any]) -> None`

### `_record_usage(db: Session, *, user_id: int, device_uuid: str, source: str, kind: str, model_id: Optional[str] = None, latency_ms: Optional[float] = None, tokens: Optional[int] = None, meta: Optional[Dict[str, Any]] = None, ts: Optional[float] = None) -> ApiUsage`

### `_infer_kind(path: str) -> Optional[str]`

Map a node API path to a usage kind; ``None`` = not metered.

### `_owned_device(device_id: str, user: User, db: Session) -> Device`

### `_authenticate_device_token(token: str, device_id: Optional[str], db: Session) -> Tuple[Device, Dict[str, Any]]`

Validate a ``domain='device'`` JWT against the target device.

### `_principal(request: Request, db: Session) -> Tuple[str, Any, Optional[Device]]`

Resolve the caller for dual-auth endpoints.

Returns ``("device", payload, Device)`` for a node JWT or
``("user", User, None)`` for a user credential (bearer/session/x-api-key).

### `_check_relay_scope(principal: Any, method: str) -> None`

Enforce credential scopes on the tunnel relay.

``get_current_user`` accepts scoped automation keys (and scoped
JWTs) — without this check a read-only key could relay arbitrary
mutations (captures, model deploys, actuation) to the owner's
devices. Read operations need ``device:read`` (or the superset
``device:control``); everything else requires ``device:control``.
A principal with no scope claim (plain user token) is unconstrained.

### `_sse(evt: Dict[str, Any]) -> str`

One SSE frame — id/event/data fields, matching the app EventFeed
parser (kind rides the `event:` field, the doc rides `data:`).
