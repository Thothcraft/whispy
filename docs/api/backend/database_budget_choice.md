# `database.budget_choice`

<small>`database/budget_choice.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/budget_choice.py)</small>

One bounded choice record per account; no content, event history, or quota mutations.

## class `BudgetChoiceConflict(ValueError)`

The account already chose differently for this budget period.

## Functions

### `get_choice(uid: str, period: str, *, firestore_client: Any = None) -> dict[str, Any] | None`

### `set_choice(uid: str, period: str, choice: str, dont_ask_again: bool, *, firestore_client: Any = None) -> dict[str, Any]`

## Internal functions

### `_reference(client: Any, uid: str) -> Any`

### `_store(transaction: Any, ref: Any, period: str, choice: str, dont_ask_again: bool) -> dict[str, Any]`

`@firestore.transactional`
