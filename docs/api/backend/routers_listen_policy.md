# `routers.listen.policy`

<small>`routers/listen/policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/policy.py)</small>

Session-start Redis boundary. Never called by the audio/frame path.

**`POLICY_TTL_SECONDS`** = `24 * 60 * 60`

**`REDIS_TIMEOUT_SECONDS`** = `0.075`

**`MAX_POLICY_BYTES`** = `64 * 1024`


## Functions

### `policy_key(uid: str, identity: str) -> str`

### `record_source(source, policy)`

### `async load_listen_policy(uid, identity, *, resolver, redis_client = None)`

First writer wins; a restart loads without consulting current env.

A healthy first write is resolved; invalid state or Redis faults are fallback.
One total timeout covers pool acquisition and I/O. No worker thread is used.

### `async persist_conversation_policy(host, conversation_id)`

Additive alias at conversation lifecycle boundaries, never per frame.

### `async initialize_session_policy(host)`

## Internal functions

### `_source_counter()`

`@lru_cache(maxsize=1)`

### `async _client(injected = None)`

`@asynccontextmanager`

### `_decode(raw)`
