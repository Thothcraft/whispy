# `utils.dream_harness_transport`

<small>`utils/dream_harness_transport.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dream_harness_transport.py)</small>

One gateway tool/verifier turn; reserved policy and configured fallback stay gateway-owned.

**`MAIN_LANE`** = `'omi:auto:dream-reasoning'`

**`VERIFY_LANE`** = `'omi:auto:dream-verify'`

**`CONTEXT_TOKENS`** = `1048576`

**`DREAM_PROVIDER`** = `'gemini'`

**`DREAM_MODEL`** = `'gemini-3.8-flash'`


## class `CapacityWait(RuntimeError)`

### `__init__(self, message = 'dream_capacity_wait', *, retryable = False)`

## class `PreTokenFailure(RuntimeError)`

## Functions

### `accounted_usage(turn, aggregate, ceiling)`

### `input_bytes(messages, mount)`

### `message_bytes(messages)`

### `input_token_estimate(messages, mount, *, prior_prompt_tokens = None, prior_message_count = 0)`

First turn: whole payload bytes / 3.5. Later turns: last real prompt plus new bytes / 3.5.

### `attempt_room(messages, mount, *, prior_prompt_tokens = None, prior_message_count = 0, cached_tokens_estimate = None, completion_limit = 4096)`

One attempt: estimated input plus bounded completion. No second-attempt halving.

### `usage_turn(value)`

### `turn_from_usage(aggregate, ceiling)`

### `async model_turn(uid, lane, mount, messages, *, completion_limit = 4096, model_seconds: float = 480, on_usage = None, usage_sink = None, prior_prompt_tokens = None, prior_message_count = 0, cached_tokens_estimate = None, reserved_only = False)`

## Internal functions

### `_required_int(value)`

### `_apply_cost(turn, micro, status)`

### `_zero_turn()`

### `_price_aggregate(turn, aggregate, ceiling)`
