# `utils.llm.action_item_normalization`

<small>`utils/llm/action_item_normalization.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/action_item_normalization.py)</small>

Deterministic normalization shared by action-item extraction routes.

## Functions

### `normalize_action_item_due_dates(action_items: List[ActionItem], *, user_tz: Any, now: datetime, log_past_due_clears: bool) -> List[ActionItem]`
