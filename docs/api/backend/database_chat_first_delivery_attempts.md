# `database.chat_first_delivery_attempts`

<small>`database/chat_first_delivery_attempts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/chat_first_delivery_attempts.py)</small>

Derived delivery attempts and terminal records for Chat-first intents.

**`INTENTS_COLLECTION`** = `'chat_first_proactive_intents'`

**`DELIVERY_ATTEMPTS_COLLECTION`** = `'chat_first_delivery_attempts'`

**`DEAD_LETTERS_COLLECTION`** = `'chat_first_dead_letters'`

**`TRANSIENT_DEAD_LETTER_REPAIR_AGE`** = `timedelta(hours=6)`

**`UNACKNOWLEDGED_DEAD_LETTER_REASON`** = `'unacknowledged_after_fetch_budget'`

**`KERNEL_FAILURE_DEAD_LETTER_REASON`** = `'permanent_rejection:kernel_materialization_failed'`

**`TRANSIENT_DEAD_LETTER_REASONS`** = `frozenset({UNACKNOWLEDGED_DEAD_LETTER_REASON, KERNEL_FAILURE_DEAD_LETTER_REASON})`

**`UNACKNOWLEDGED_FETCH_BUDGET`** = `20`


## class `ChatFirstMalformedDeliveryAttempt(RuntimeError)`

## class `DeliveryAttemptState(BaseModel)`

The bounded sibling schema; intent blocks never revalidate on a poll.

- **`model_config`** = `ConfigDict(extra='ignore', frozen=True)`
- **`fetch_count`** = `int`
- **`last_fetched_at`** = `datetime | None`
- **`requeue_count`** = `int`
- **`materialization_attempts`** = `int`
- **`last_rejection_code`** = `str | None`
- **`last_rejection_at`** = `datetime | None`
- **`first_deferred_at`** = `datetime | None`
- **`last_deferral_at`** = `datetime | None`

## Functions

### `user_ref(uid: str, *, firestore_client: Any)`

### `intent_ref(uid: str, intent_id: str, *, firestore_client: Any)`

### `delivery_attempt_ref(uid: str, intent_id: str, *, firestore_client: Any)`

### `dead_letter_ref(uid: str, intent_id: str, *, firestore_client: Any)`

### `intent_with_delivery_attempt(intent: ProactiveIntent, snapshot: Any) -> ProactiveIntent`

### `valid_attempt_value(_intent: ProactiveIntent, field: str, value: Any) -> bool`

### `reset_malformed_delivery_attempt(intent: ProactiveIntent, raw: dict[str, Any], *, now: datetime) -> dict[str, Any]`

Preserve every independently valid field and spend the next fetch.

### `dead_letter_payload(intent: ProactiveIntent, *, terminal_at: datetime) -> dict[str, Any]`

Keep the complete terminal record while ensuring repair ordering is non-null.

### `move_to_dead_letters(write_transaction: Any, *, intent_ref_value: Any, dead_letter_ref_value: Any, intent: ProactiveIntent, terminal_at: datetime) -> None`

### `requeue_transient_dead_letter(uid: str, intent_id: str, *, account_generation: int, now: datetime, firestore_client: Any) -> ProactiveIntent | None`

### `repair_transient_dead_letters(uid: str, *, account_generation: int, limit: int, now: datetime, firestore_client: Any, requeue: Any = requeue_transient_dead_letter) -> bool`

Repair a bounded terminal window; return whether the serving query failed.
