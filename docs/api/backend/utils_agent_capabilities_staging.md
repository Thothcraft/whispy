# `utils.agent_capabilities.staging`

<small>`utils/agent_capabilities/staging.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/staging.py)</small>

The harness's immediate schema/grounding/authority boundary. Staging never writes.

## class `Staged`

Decorators: `dataclass`

- **`id`** = `str`
- **`key`** = `str`
- **`operation`** = `HarnessEdit | Term | HarnessQuestion`
- **`kind`** = `str`
- **`refs`** = `tuple[str, ...]`
- **`fences`** = `dict[str, Any]`
- **`records`** = `dict[str, Any]`
- **`value`** = `int`
- **`why_it_matters`** = `str`

### `payload(self)`

## Functions

### `references(operation: HarnessEdit | Term | HarnessQuestion) -> tuple[str, ...]`

### `question_key(question)`

### `async stage(uid, operation: HarnessEdit | Term | HarnessQuestion, records, *, authority, value = 3, why_it_matters = '')`
