# `database.cells._validation`

<small>`database/cells/_validation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/_validation.py)</small>

Validation shared by every space-scoped entry point.

**`_ID`** = `re.compile('^[A-Za-z0-9_.:@-]{1,128}$')`

**`_ENTITY`** = `re.compile('^[a-z][a-z0-9_]{0,39}$')`


## Functions

### `validate_id(value: object) -> None`

### `validate_address(entity: object, entity_id: object) -> None`

### `validate_document(value: object) -> None`
