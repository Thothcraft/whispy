# `server.event_delivery`

<small>`server/event_delivery.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/event_delivery.py)</small>

Outbound webhook delivery for :class:`EventSubscription` rows.

When a ``node_event`` row commits, :func:`enqueue` fans it out to every
enabled subscription owned by the event's user (``kinds``/``device_id``
filtered). Each delivery is a durable :class:`EventDelivery` row; the
scheduler calls :func:`drain` every second to POST due rows — signed
``X-Thoth-Signature: sha256=<hmac(secret, raw_body)>`` — with bounded
exponential backoff. Failures never drop silently: the row carries the
last error/status code for inspection and dead-letter filtering.

**`_BACKOFF_S`** = `(5, 30, 120, 600)`

**`_TIMEOUT_S`** = `10.0`

**`_MAX_BODY_BYTES`** = `64 * 1024`


## Functions

### `enqueue(user_id: int, event: Dict[str, Any]) -> int`

Queue one delivery per matching subscription. Returns count.

### `drain(limit: int = 50) -> int`

Attempt all due deliveries; called by the scheduler.

Three phases so a DB session is never held across outbound HTTP —
a hung subscriber endpoint used to pin a pooled connection for the
full request timeout and starve the API.

## Internal functions

### `_matches(sub: EventSubscription, event: Dict[str, Any]) -> bool`

### `_load_delivery(db, delivery: EventDelivery) -> Dict[str, Any]`

Resolve the delivery's subscription + event into a detached
request spec. Runs inside the fetch session — no HTTP here.

### `_post(spec: Dict[str, Any]) -> Dict[str, Any]`

Fire one webhook POST. No DB session held — pure network.

### `_apply_result(db, delivery_id: int, result: Dict[str, Any]) -> None`

Persist one delivery outcome in a fresh session.

### `_fail_or_retry(delivery: EventDelivery, error: str) -> None`
