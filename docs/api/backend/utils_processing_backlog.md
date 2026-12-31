# `utils.processing_backlog`

<small>`utils/processing_backlog.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/processing_backlog.py)</small>

Backend-owned estimates and explicit backlog intent, additive behind admission flags.

## Functions

### `whole_percent(value: float) -> int`

Half-up whole percent. 12.5 displays as 13; a non-positive ratio is 0.

### `defer_estimate(conversation: Any) -> dict`

### `snapshot(uid: str, *, allowance = None, audio = None, summary = None, paid = None) -> ProcessingBacklog | None`

A Free owner with waiting work reads ``capped``: no process action, and the route's 402.

### `manual_choice_in_scope(uid: str) -> bool`

The process route's 404 gate; an out-of-scope tap is still counted.

### `choose(uid: str, *, request_key: str, automatic: bool = False, intent_at: Any = None, trial: bool = False) -> dict | None`

A tap, a paid conversion (``automatic``), or the one-per-account trial grant (``trial``).

### `is_active(row: dict) -> bool`

### `rolls(row: dict, remaining: float | None) -> bool`

An earlier month's tap or trial grant continues; a conversion stays in its month.

``remaining`` is the owner's current capacity; None is the catalog's
unlimited marker. A finite plan (Plus) keeps the monthly tap, so prior
consent never spends a new month's allowance. A trial grant keeps its own
hours across the month, since the daily limit can carry it past the boundary.

### `allowance_increased(previous: Any, current: Any) -> bool`

Compare catalog allocations, never Stripe amounts or a calendar renewal.

Period validity is normalized for identity comparison only. This cannot
authorize work: choose() separately resolves the real funded allowance.

## Internal functions

### `_choose(uid: str, *, request_key: str, automatic: bool, intent_at: Any, trial: bool = False) -> tuple[dict | None, BacklogChoiceOutcome]`
