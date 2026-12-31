# `utils.conversations.historical_projection`

<small>`utils/conversations/historical_projection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/historical_projection.py)</small>

Read-time ``summary_on_open`` projection for historical-tier (T1+) rows.

Import-light on purpose: list and detail reads load it with the router, while the
generating path (``historical_summary``) is imported only by the handlers that run it.

## Functions

### `summary_on_open(row: Mapping[str, Any]) -> bool`

### `project(row: dict[str, Any]) -> dict[str, Any]`

Wire copy advertising ``summary_on_open``; nothing is stored.

### `admit_reprocess(uid: str, conversation_id: str, row: Mapping[str, Any]) -> list[tuple[str, str]]`

A historical row's ``/reprocess`` (old builds' Summarize CTA) takes the open endpoint's gates.

### `release(slots: list[tuple[str, str]]) -> None`
