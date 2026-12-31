# `routers.listen.registry`

<small>`routers/listen/registry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/registry.py)</small>

Process-local registry of active listen sessions for proactive-message delivery.

Cloud-generated proactive messages (mentor, third-party apps) are produced in
whichever process runs the realtime integrations — the backend when the pusher
is not configured, or the pusher subservice when it is. Either producer
publishes the message to Redis; this registry maps a uid to the live sessions
in this process so the subscriber can forward the event to the right websocket
without any Redis knowledge of client sockets.

**`PROACTIVE_MESSAGE_CHANNEL`** = `'proactive_message:listen'`


## Functions

### `register(session: Any) -> None`

### `unregister(session: Any) -> None`

### `async proactive_message_dispatcher(client: Any = None) -> None`

## Internal functions

### `_sessions_for(uid: str) -> List[Any]`
