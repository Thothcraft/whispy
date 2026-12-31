# `server.event_bus`

<small>`server/event_bus.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/event_bus.py)</small>

In-process event fan-out for user-facing event streams.

``node_ws._write_event`` is the single choke point where node events land
(WS frames + REST fallback). It calls :func:`publish` with the persisted
event dict; SSE subscribers registered via :func:`subscribe` receive it
immediately — no polling, no broker.

Single-process deployments only: the bus is per-process state (same
constraint as the node WS registry). Safe to call from sync code running
inside a worker thread (``asyncio.to_thread``) or the event loop — delivery
uses ``loop.call_soon_threadsafe`` when a subscriber lives on a different
loop.

## Functions

### `subscribe(user_id: int) -> 'asyncio.Queue[Dict[str, Any]]'`

Register a subscriber for ``user_id``'s events.

Must be called on the event loop that will consume the queue.
Caller must ``unsubscribe`` when done.

### `unsubscribe(user_id: int, q: 'asyncio.Queue[Dict[str, Any]]') -> None`

### `publish(user_id: int, event: Dict[str, Any]) -> int`

Deliver ``event`` to all live subscribers of ``user_id``.

Returns the number of subscribers notified. Never raises — a dead
queue is dropped silently.

### `subscriber_count(user_id: Optional[int] = None) -> int`

## Internal functions

### `_safe_put(q: 'asyncio.Queue[Dict[str, Any]]', event: Dict[str, Any]) -> None`
