# `utils.agent_capabilities.registry`

<small>`utils/agent_capabilities/registry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/registry.py)</small>

One declaration per capability kind; shared dispatch contains no kind chains.

**`KINDS`** = `{'spelling': Kind('validate_spelling', 'apply_spelling', 'patch_spelling', key_rule='spelling', verifier_checks=('spelli`

**`ALL_EDIT_KINDS`** = `{name: spec for name, spec in KINDS.items() if spec.tool == 'propose_edit'}`

**`EDIT_KINDS`** = `{name: spec for name, spec in ALL_EDIT_KINDS.items() if not spec.dream_only}`

**`AUTO`** = `frozenset((name for name, spec in KINDS.items() if spec.default_policy == 'auto'))`


## class `Kind`

Decorators: `dataclass(frozen=True)`

- **`validation`** = `str`
- **`application`** = `str`
- **`patcher`** = `str | None`
- **`schema_rule`** = `str`
- **`default_policy`** = `str`
- **`key_rule`** = `str`
- **`view_rule`** = `str`
- **`allowed_fields`** = `tuple[str, ...]`
- **`collections`** = `tuple[str, ...]`
- **`tool`** = `str`
- **`verifier_checks`** = `tuple[str, ...]`
- **`deterministic_sufficient`** = `bool`
- **`dream_only`** = `bool`

### `validate(self, *args, **kwargs)`

### `apply(self, *args, **kwargs)`

### `patch(self, *args, **kwargs)`

### `schema(self, edit)`

### `key(self, edit, records)`

### `undo(self, uid, change_id, undone = True)`

### `change_view(self, edit, records)`

## Functions

### `get_kind(name)`

### `journal_fields()`

Allowed patch surface derives from each capability declaration.

## Internal functions

### `_call(module, name, *args, **kwargs)`
