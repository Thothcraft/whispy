# `models.agent_edit`

<small>`models/agent_edit.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/agent_edit.py)</small>

Shared reversible edit contract, additive to the released Review edit arm.

## class `HarnessEdit(Strict)`

- **`_dream_authority`** = `ClassVar[bool]`
- **`kind`** = `str`
- **`target`** = `str`
- **`other`** = `str`
- **`before`** = `str`
- **`after`** = `str`
- **`effective_from`** = `str`
- **`reason`** = `str`
- **`evidence`** = `list[str]`
- **`value`** = `int`
- **`why_it_matters`** = `str`

### `semantics(self)`

`@model_validator(mode='after')`

## class `DreamHarnessEdit(HarnessEdit)`

Private planner model; never added to the released Review response arm.

- **`_dream_authority`** = `ClassVar[bool]`
- **`kind`** = `str`
- **`other`** = `str`
- **`evidence`** = `list[str]`
