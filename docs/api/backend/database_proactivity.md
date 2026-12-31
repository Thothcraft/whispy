# `database.proactivity`

<small>`database/proactivity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/proactivity.py)</small>

One durable item per proactive evaluation, shared by every client surface.

**`ITEMS`** = `'proactivity_items'`

**`DAYS`** = `'proactivity_budget_days'`

**`CONTROLS`** = `'proactivity_producer_controls'`

**`PREFERENCES`** = `'proactivity_preferences'`

**`POSITIVE`** = `frozenset({'opened', 'accepted', 'thumbs_up', 'replied'})`

**`ACTIONS`** = `POSITIVE | {'shown', 'thumbs_down', 'producer_disabled', 'dismissed', 'timeout'}`


## Functions

### `client_or_default(client: Any = None) -> Any`

### `user_ref(client: Any, uid: str) -> Any`

### `item_ref(client: Any, uid: str, item_id: str) -> Any`

### `data_at(ref: Any, tx: Any = None) -> dict[str, Any]`

### `read_owner(client: Any, uid: str, tx: Any = None) -> tuple[dict[str, Any], str]`

### `source_ref(client: Any, uid: str, kind: str, source_id: str) -> Any`

### `source_visible(client: Any, uid: str, item: dict[str, Any], tx: Any = None) -> bool`

### `admission_records(client: Any, uid: str, producer: Producer, tx: Any, now: datetime) -> tuple[str, int]`

### `claim_item(*, uid: str, producer: str, source_kind: str, source_id: str, source_revision: str, source_event_id: str, source_surface: str = 'server', firestore_client: Any = None, now: datetime | None = None) -> dict[str, Any]`

### `publish_item(*, uid: str, item_id: str, claim_token: str, encrypted_content: str = '', state: str = 'ready', reason: str = '', source_guard: dict[str, Any] | None = None, firestore_client: Any = None, now: datetime | None = None) -> None`

### `record_mentor_chat(*, uid: str, item_id: str, claim_token: str, status: str, message_id: str = '', firestore_client: Any = None, now: datetime | None = None) -> None`

Confirm the message/item association only after the chat write returns.

### `record_usefulness_score(*, uid: str, item_id: str, claim_token: str, score: float, firestore_client: Any = None, now: datetime | None = None) -> None`

Persist one content-free judge score under the existing claim/deletion fence.

### `record_outcome(*, uid: str, item_id: str, event_id: str, action: str, surface: str, channel: str, firestore_client: Any = None, now: datetime | None = None) -> dict[str, Any]`

### `record_server_outcome(item_id: str, action: str, *, uid: str, firestore_client: Any = None, now: datetime | None = None) -> dict[str, Any]`

### `feed_query(client: Any, uid: str, start: datetime, limit: int) -> Any`

### `list_feed(*, uid: str, limit: int = 20, cursor: str = '', firestore_client: Any = None, now: datetime | None = None) -> tuple[list[dict[str, Any]], str, bool]`

### `cohort_query(client: Any, name: str, start: datetime, end: datetime) -> Any`

### `metric_verdict(producer: Producer, totals: dict[str, int]) -> str`

### `refresh_health(name: str, *, firestore_client: Any = None, now: datetime | None = None) -> dict[str, Any]`

### `claim_push(*, uid: str, item_id: str, firestore_client: Any = None, now: datetime | None = None) -> dict[str, Any]`

### `finish_push(*, uid: str, item_id: str, status: str, firestore_client: Any = None, now: datetime | None = None) -> None`

### `validate_push(*, uid: str, item_id: str, firestore_client: Any = None, now: datetime | None = None) -> None`

Last read fence immediately before external dispatch; never consumes quota twice.

### `purge_source_items(*, uid: str, source_kind: str, source_id: str, firestore_client: Any = None) -> None`

Clear derived content after source deletion, keeping content-free cost evidence.
