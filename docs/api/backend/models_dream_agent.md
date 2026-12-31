# `models.dream_agent`

<small>`models/dream_agent.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/dream_agent.py)</small>

Historical anonymous feedback payload; planning lives in dream_harness.

## class `Feedback(Strict)`

- **`component`** = `Literal['transcription', 'notes', 'memory', 'people', 'entities', 'tasks', 'dream']`
- **`failure_class`** = `Literal['spelling', 'duplicate', 'missing_evidence', 'stale_state', 'routing', 'budget', 'success', 'none', 'ok']`
- **`severity`** = `Literal['info', 'warning', 'error']`
- **`count`** = `int`
- **`latency_ms`** = `float`
- **`error_rate`** = `float`
- **`reproduction`** = `str`
