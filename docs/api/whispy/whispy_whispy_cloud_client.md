# `whispy.whispy.cloud.client`

<small>`whispy/whispy/cloud/client.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/cloud/client.py)</small>

Whispy cloud client — authenticated access to the Brain v1 API.

import whispy
client = whispy.Client()                      # ~/.whispy/credentials.json
client = whispy.Client(api_key="wk_...")      # scoped automation key
for device in client.devices():
    print(device.name, device.online)

**`DEFAULT_BASE_URL`** = `os.getenv('WHISPY_API_URL', 'https://api.thothcraft.com')`

**`_CREDENTIALS_PATH`** = `os.path.expanduser(os.getenv('WHISPY_CREDENTIALS', '~/.whispy/credentials.json'))`


## class `Client`

Remote client for the Brain v1 API.

Credentials resolution order:

1. explicit ``api_key``/``token`` argument
2. ``WHISPY_API_KEY`` env var
3. ``~/.whispy/credentials.json`` (written by :meth:`login`)

### `__init__(self, base_url: Optional[str] = None, api_key: Optional[str] = None, token: Optional[str] = None, timeout: int = 30)`

### `login(cls, email: Optional[str] = None, password: Optional[str] = None, base_url: Optional[str] = None, *, api_key: Optional[str] = None) -> 'Client'`

`@classmethod`

Authenticate and persist credentials for later sessions.

### `account(self) -> Dict[str, Any]`

### `devices(self) -> List[RemoteDevice]`

### `device(self, name_or_id: str) -> RemoteDevice`

Resolve a device by name (``thoth-pi-a``), id, or stable_uuid.

### `models(self) -> List[Dict[str, Any]]`

### `deployments(self, device_id: Optional[str] = None) -> List[Dict[str, Any]]`

### `deploy(self, model_id: str, device_id: str) -> Dict[str, Any]`

### `captures(self, device_id: Optional[str] = None) -> List[Dict[str, Any]]`

### `capture_start(self, device_id: str, sensors: Optional[List[str]] = None, label: Optional[str] = None) -> Dict[str, Any]`

Start a synchronized capture on a node (remote control).

Rides the same ``POST /v1/devices/{id}/captures`` contract the
portal uses — Brain relays to the node over its WS tunnel.
``sensors=None`` captures every available sensor at its native
rate (node-side default).

### `capture_stop(self, capture_id: str) -> Dict[str, Any]`

### `capture_label(self, capture_id: str, label: str, device_id: Optional[str] = None, start: Optional[float] = None, end: Optional[float] = None) -> Dict[str, Any]`

Manual label on a running/stopped capture.

### `node_api(self, device_id: str, method: str, path: str, body: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

Generic REST→WS relay to a node's local API (§3).

``GET /api/v1/context``, ``POST /api/captures/start``, automations,
actuators — anything the node serves is reachable remotely without
a VPN; the node answers over its outbound WS tunnel.

### `context(self, key: Optional[str] = None, entity_id: Optional[str] = None, active_only: bool = False) -> List[Dict[str, Any]]`

Current context states (``GET /v1/context/state``).

### `context_snapshot(self) -> Dict[str, Any]`

Entities + relationships + live states in one document.

### `context_map(self) -> Dict[str, Any]`

Stable semantic map — persons/places/devices/activities/objects,
active relationships + states, builder status (``GET /v1/context/map``).

### `scenes(self, device_id: Optional[str] = None, limit: int = 20) -> List[Dict[str, Any]]`

Latest node uplinks (``context.descriptors.v1``), newest first.

Each item: ``{device_id, timestamp, scene, predictions, sensors}``
where ``sensors[id]`` has ``type``, ``text``, ``cues`` and the
physical ``fields`` — what the context builder reads.

### `context_rebuild(self, window_s: float = 900.0, dry_run: bool = False) -> Dict[str, Any]`

Run one LLM context-builder pass now over the last ``window_s``
of descriptor evidence (``POST /v1/context/rebuild``).

### `context_events(self, key: Optional[str] = None, since: Optional[float] = None, limit: int = 200) -> List[Dict[str, Any]]`

Context transitions (``GET /v1/context/events``).

### `events(self, device_id: Optional[str] = None, kind: Optional[str] = None, since: Optional[str] = None, limit: int = 50) -> List[Dict[str, Any]]`

Node event feed (``GET /v1/events``).

### `event_stream(self, device_id: Optional[str] = None, kind: Optional[str] = None, last_event_id: Optional[str] = None, timeout: int = 0)`

Subscribe to the live event stream — SSE, no polling.

Yields parsed event dicts as they arrive. ``last_event_id``
resumes after a reconnect (Brain replays rows > id). Caller
controls reconnect policy — a simple ``for`` loop over a
reconnecting generator covers drop-reconnect.

### `rules(self) -> List[Dict[str, Any]]`

### `add_rule(self, name: str, when: Dict[str, Any], then: Dict[str, Any], cooldown_s: float = 0.0) -> Dict[str, Any]`

Create an edge-triggered context rule, e.g.::

client.add_rule("occupied→lights",
    when={"key": "prediction", "equals": "occupied"},
    then={"actuator_id": "ha-light", "operation": "turn_on",
          "device_id": "..."})

### `delete_rule(self, name: str) -> Dict[str, Any]`

### `subscribe_webhook(self, url: str, kinds: Optional[List[str]] = None, device_id: Optional[str] = None) -> Dict[str, Any]`

POST every matching event to ``url`` (signed, retried).

### `face_gallery(self, ttl_s: float = 300.0)`

TTL-cached view of the enrolled gallery + PCA basis bytes.

### `fit_face_basis(self, images: List[bytes], name: str = 'default', image_size: int = 64, n_components: int = 40) -> Dict[str, Any]`

Fit a PCA basis from raw image bytes (>=2) server-side.

### `enroll_face(self, name: str, photo: bytes, mime: str = 'image/jpeg') -> Dict[str, Any]`

Enroll one face photo as a person asset (stored projection).

### `persons(self, name: Optional[str] = None) -> List[Dict[str, Any]]`

### `delete_face(self, asset_id: str) -> Dict[str, Any]`

Delete one enrolled person asset by id.

**Internal methods**

### `_load_stored_token() -> Optional[str]`

`@staticmethod`

### `_store(data: Dict[str, Any]) -> None`

`@staticmethod`

### `_verify(self) -> None`
