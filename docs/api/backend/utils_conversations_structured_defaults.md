# `utils.conversations.structured_defaults`

<small>`utils/conversations/structured_defaults.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/structured_defaults.py)</small>

Read-projection defaults for a stored ``structured`` payload.

A v3 row written before its summary carries no ``category``, and a legacy row may carry no
``title``/``overview`` or a category value no longer in ``CategoryEnum``. The app's ``Structured``
model defaults all three, so a response model that requires them must project the same defaults
before validation. The stored document is never rewritten.

**`_UNSET_CATEGORY`** = `object()`


## Functions

### `project_structured_defaults(row: dict[str, Any], *, fold_invalid_category: bool = True) -> dict[str, Any]`

Return a copy of ``row`` whose ``structured`` carries the response-model defaults.

``fold_invalid_category`` decides what a stored value outside ``CategoryEnum`` becomes. The
developer routes fold it to ``other``, matching the app model's ``set_category_default_on_error``.
A surface that already skips malformed records (MCP) passes ``False`` so its own guard keeps
deciding, and only a *missing* category is filled; such a row is returned unchanged.
