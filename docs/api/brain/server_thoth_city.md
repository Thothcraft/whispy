# `server.thoth.city`

<small>`server/thoth/city.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/city.py)</small>

Living City governance: pending civilization proposals become owner approval tasks.

Routine administration runs inside the Bedrock pack without inference; Thoth only sees
strategic proposals. Polls the local city bridge (deploy/city/bridge/edge_bridge.py).

**`TEMPLATE`** = `'city.policy'`


## Functions

### `request(path, data = None)`

### `decide(proposal_id, decision)`

### `report()`

### `enact(proposal_id, decision, wait = 12, sleep = None)`

Queue a decision and wait for the city's verdict (the bridge 202 only means queued).

### `sync(engine, data)`

Open one approval task per new pending proposal; returns the ids created.

### `current_activity(engine)`

Title of the work Thoth is overseeing right now; None when idle.

### `async watch(engine, interval = 60)`

## Internal functions

### `_url()`
