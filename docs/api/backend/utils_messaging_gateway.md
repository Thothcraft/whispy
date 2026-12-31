# `utils.messaging.gateway`

<small>`utils/messaging/gateway.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/gateway.py)</small>

Webhook admission and separately invoked durable workers; no provider branches.

**`SUPERSEDE_POLL_SECONDS`** = `2.0`


## class `ChannelTurnError(RuntimeError)`

### `__init__(self, reason)`

## class `TurnSuperseded(Exception)`

A newer user message arrived before any of this reply reached the user.

## class `Gateway`

### `__init__(self, adapter, *, store = None, turn = run_chat_turn, admission = require_access, wake = None, rate_limit = _chat_rate_limit)`

### `async webhook(self, body, headers)`

### `async process(self, path)`

### `async reenter(self, message, event: ReentryEvent, *, principal: Principal)`

### `async expired_notices(self)`

### `async drain(self, *, limit = 100)`

**Internal methods**

### `async _settle_provider_turn(self, message, ok)`

### `async _settle_unhandled(self, body)`

### `_reply_sink(self, message, **kwargs)`

### `_assert_link(self, message, link)`

### `async _process_one(self, path)`

### `_log_failure(self, error)`

### `async _process(self, path)`

### `async _process_claimed(self, path, payload)`

### `async _undo_action(self, uid, session, message, sink)`

### `async _turn(self, uid, session, message, link, principal, *, event = None, reply_sink = None, turn_guard = None, superseded = None)`

### `async _settle_failure(self, sink, uid, surface, token, *, fence = None)`

### `async _wake_pending(self, message, *, skip_path = None)`

### `async _receipts(self, uid, session, sink, runtime)`

## Functions

### `channel_name(channel)`

### `help_text(channel)`

What Omi can do here, in the channel's own command words.

### `inbound_evidence(message)`

## Internal functions

### `_worker_shutting_down()`

### `_chat_rate_limit(uid)`

### `async _typing(sink)`

`@asynccontextmanager`

### `async _refresh_typing(sink, stop)`

### `async _try_typing(sink, active = True)`

### `_replaceable(sink, runtime)`

A reply may be replaced only while the user has seen none of it and no tool changed anything.

### `async _frames_until_superseded(stream, superseded, replaceable)`

Yield the turn's frames, raising TurnSuperseded once a newer message replaces it.

A side task checks every SUPERSEDE_POLL_SECONDS and the turn stops at its next
frame. Frames are consumed in this task, never a helper task, so context variables
set inside the reply stream stay in one context. Without ``superseded`` it is a
plain pass-through.
