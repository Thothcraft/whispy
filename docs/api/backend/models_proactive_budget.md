# `models.proactive_budget`

<small>`models/proactive_budget.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/proactive_budget.py)</small>

Pure budget arithmetic for Chat-first agent-initiated turns.

**`DAILY_PROACTIVE_TURN_LIMIT`** = `10`

**`ROLLING_30_MINUTE_PROACTIVE_TURN_LIMIT`** = `2`

**`_RESERVATION_TTL`** = `timedelta(days=1)`

**`_RECENT_WINDOW`** = `timedelta(minutes=30)`


## Functions

### `normalized_budget_state(state: ProactiveBudgetState, *, now: datetime) -> ProactiveBudgetState`

Drop expired reservations and stale accounting outside the bounded horizon.

### `budget_allows(state: ProactiveBudgetState, *, now: datetime) -> bool`

Return whether one additional agent judgment may be evaluated.

Outstanding reservations count against both limits. This prevents a burst of
judged-but-not-yet-materialized intents from bypassing the mechanical cost
gate, while receipts remain the only moment that records a consumed turn.

### `reserve_budget(state: ProactiveBudgetState, *, intent_id: str, now: datetime) -> ProactiveBudgetState`

Reserve one budget slot for an agent-tier intent in the creating transaction.

### `account_materialization(state: ProactiveBudgetState, *, intent_id: str, now: datetime) -> ProactiveBudgetState`

Convert a reservation into a consumed turn after a kernel receipt.

## Internal functions

### `_as_utc(value: datetime) -> datetime`
