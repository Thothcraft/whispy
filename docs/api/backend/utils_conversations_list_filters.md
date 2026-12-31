# `utils.conversations.list_filters`

<small>`utils/conversations/list_filters.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/list_filters.py)</small>

Shared date and disjunction validation for conversation list/count requests.

**`MAX_IN_FILTER_VALUES`** = `20`


## Functions

### `aware_datetime(value: datetime) -> datetime`

### `reject_oversized_filter(values: List[str], field_name: str) -> None`
