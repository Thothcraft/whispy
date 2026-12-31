# `utils.pusher_record_close`

<small>`utils/pusher_record_close.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/pusher_record_close.py)</small>

Bounded v3 close/abort wire state; custody proof remains in the audio drain.

**`VERSION`** = `3`

**`CAPABILITY_OPCODE`** = `204`

**`RESULT_OPCODE`** = `206`

**`MAX_CLOSES`** = `128`


## class `PendingClose`

Decorators: `dataclass`

- **`request_id`** = `str`
- **`socket`** = `object`
- **`prepared`** = `bool`
- **`frozen`** = `bool`
- **`base`** = `int`
- **`sent`** = `int`
- **`deadline`** = `float`
- **`abort_deadline`** = `float`
- **`reported_fallbacks`** = `set[str]`

## class `PusherCloseState`

### `__init__(self, negotiated)`

### `audio(self, cid, size)`

### `prepare(self, cid, request_id, closing)`

### `commit(self, cid, request_id, watermark, *, accept = True)`

### `abort(self, cid, request_id, watermark, *, accept = True)`

Atomic exact-request terminal choice after the source's ordered tail proof.

### `blocks(self, cid, active)`

### `retire(self, cid)`

Reclaim active wire slots only after the drain's terminal proof path.

Recent terminal replies remain idempotent. An evicted old request must
prepare anew and acquire its own producer fence, never inherit proof.

## Functions

### `capability_frame()`

### `result_frame(cid, request_id, phase, status, watermark = 0)`
