# `utils.proactivity`

<small>`utils/proactivity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/proactivity.py)</small>

Server-only composition boundary for v2 producers and delivery.

## Functions

### `async ensure_admitted(uid: str, producer: str) -> None`

### `async claim_item(*, uid: str, producer: str, source: dict[str, str]) -> dict[str, Any]`

### `async run_proactivity_model(*, item: dict[str, Any], step: str, request: dict[str, Any]) -> dict[str, Any]`

### `async publish_item(*, item: dict[str, Any], content: dict[str, str], target: ProactivityTarget, source_guard: dict[str, Any] | None = None) -> None`

### `async record_mentor_chat(*, item: dict[str, Any], status: str, message_id: str = '') -> None`

### `async record_usefulness_score(*, item: dict[str, Any], score: float) -> None`

### `async close_item(*, item: dict[str, Any], state: str, reason: str = '') -> None`

### `decode_feed_item(uid: str, item: dict[str, Any]) -> ProactivityFeedItem`

### `push_payload(item: dict[str, Any]) -> dict[str, str]`

### `async push_item(*, item: dict[str, Any]) -> None`

### `async record_server_outcome(item_id: str, action: str, *, uid: str) -> dict[str, Any]`

## Internal functions

### `_admit(uid: str, producer: str) -> None`

### `_push_preferences(uid: str) -> None`

### `_publish_listen_wakeup(uid: str, payload: dict[str, str]) -> None`
