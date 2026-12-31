# `utils.agent_capabilities.limits`

<small>`utils/agent_capabilities/limits.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/limits.py)</small>

Resource limits for owner-scoped agent sessions.

## class `SessionLimits`

Decorators: `dataclass(frozen=True)`

- **`bucket`** = `str`
- **`turns`** = `int`
- **`tools`** = `int`
- **`read_bytes`** = `int`
- **`read_call_bytes`** = `int`
- **`tokens`** = `int`
- **`verification_tokens`** = `int`
- **`completion_tokens`** = `int`
- **`verifier_completion_tokens`** = `int`
- **`edits`** = `int`
- **`questions`** = `int`
- **`model_seconds`** = `int`
- **`verifier_seconds`** = `int`
