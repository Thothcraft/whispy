# `thoth.events`

<small>`thoth/events.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/events.py)</small>

Local live-event fanout — feeds the node's SSE stream (contract §5).

One process-local hub; producers publish ``(kind, data)`` tuples and any
number of consumers hold bounded queues. Slow consumers shed the oldest
events rather than backpressuring producers — the hub carries UI/live
data, never the uplink path (observation durability lives in
``ObservationSpool``).

## class `EventHub`

### `__init__(self, max_per_subscriber: int = 256)`

### `publish(self, kind: str, data: Dict[str, Any]) -> int`

Broadcast one event; returns its stream sequence id.

### `subscribe(self) -> 'queue.Queue'`

### `unsubscribe(self, q: 'queue.Queue') -> None`

### `stream(self, q: 'queue.Queue', keepalive_s: float = 15.0) -> Iterator[Tuple[int, str]]`

Yield ``(seq, sse_line)`` until unsubscribed; emits a comment
keepalive every ``keepalive_s`` so proxies hold the socket.
