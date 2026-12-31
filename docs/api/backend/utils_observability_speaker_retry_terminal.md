# `utils.observability.speaker_retry_terminal`

<small>`utils/observability/speaker_retry_terminal.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/speaker_retry_terminal.py)</small>

Cached export of durable retry counts; replicas mirror, never sum them.

**`TERMINALS`** = `RetryTerminals()`


## class `RetryTerminals(Collector)`

### `__init__(self)`

### `describe(self)`

### `publish(self, shards, *, observed_at)`

### `collect(self)`
