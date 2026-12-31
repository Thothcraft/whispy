# `server.actuation`

<small>`server/actuation.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/actuation.py)</small>

Actuation dispatch — Brain → Thoth node local API (§17).

An :class:`ActionRequest` row is the durable, idempotent envelope; this
module performs the real dispatch over the node's authenticated local
API::

    POST http://{host}:{port}/api/v1/actuators/{actuator_id}/actions
    Authorization: Bearer <node local token>
    {"operation": ..., "params": {...}, "timeout_seconds": ...,
     "action_id": ..., "expires_at": ..., "origin": ...}

The node deduplicates on ``action_id`` and refuses expired actions, so a
replayed dispatch is handled idempotently end to end. Dispatch failures
leave the request ``queued`` with ``attempts`` incremented — bounded
retries, never silent infinite retry.

Device reachability comes from ``Device.hardware_info["local_api"]``::

    {"host": "10.0.0.88", "port": 5001, "token": "<node local token>"}

provisioned at pairing/registration time.

**`TERMINAL_STATUSES`** = `frozenset({'succeeded', 'failed', 'unsupported', 'expired'})`


## Functions

### `resolve_actuator_targets(db: Session, user_id: int, actuator_id: str) -> List[Dict[str, Any]]`

Map an actuator reference to the devices that advertise it.

``actuator_id`` in a rule may be a concrete actuator id
(``light-c483``), a kind (``light``), or a name (``gad-room``) — the
node's reported ``hardware_info.actuators`` inventory is searched for
all three. Online devices sort first; each hit is
``{"device": Device, "actuator_id": <resolved concrete id>}`` so a
rule written against a kind still targets the real actuator id.

### `device_endpoint(device: Device) -> Optional[Dict[str, Any]]`

Resolve a device's local-API endpoint from its reported inventory.

### `dispatch_action(db: Session, action: ActionRequest, *, now: Optional[datetime] = None) -> ActionRequest`

Attempt one dispatch of a queued ActionRequest.

Idempotent: terminal statuses return immediately; ``action_id`` is
sent to the node so a replayed dispatch is deduplicated there too.
Expired requests transition to ``expired`` without executing.

### `retry_queued(db: Session, user_id: int, limit: int = 50) -> int`

Dispatch every queued, unexpired action for a user (bounded).

## Internal functions

### `_post_action(endpoint: Dict[str, Any], actuator_id: str, body: Dict[str, Any], timeout: float = 8.0) -> Dict[str, Any]`
