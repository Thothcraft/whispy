# `utils.user_clock`

<small>`utils/user_clock.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/user_clock.py)</small>

Resolve the display clock a user's model-facing timestamps are rendered in.

Owns the stored-timezone lookup so ``utils.model_text`` stays a pure formatter that models and
offline tooling can import without a database client.

## Functions

### `clock_for_uid(uid: str) -> DisplayClock`

Resolve from the stored user timezone. Only for callers without a chat turn (MCP, REST).

### `clock_for_turn(configurable: Optional[Mapping[str, Any]], uid: Optional[str] = None) -> DisplayClock`

Resolve the clock for a chat turn.

Prefers the zone the turn already resolved (the same one the prompt's current-datetime block
uses), so tool output and prompt can never disagree. Falls back to the stored timezone only
when the turn did not carry one.

### `clock_for_config(config: Any, uid: Optional[str] = None) -> DisplayClock`

Resolve from a LangChain ``RunnableConfig`` (or ``None``) as chat tools receive it.
