# `utils.dream_agent`

<small>`utils/dream_agent.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dream_agent.py)</small>

One owner session, two independent verifiers, one reversible effect boundary.

**`TAIL_BUDGET_NOTICE_THRESHOLD`** = `0.2`

**`VERIFY_ALLOWANCE_FACTOR`** = `2`

**`MATERIAL_MEDIUM`** = `5`

**`MATERIAL_HEAVY`** = `16`

**`_FAILURE_STAGES`** = `{('dream_seed.py', 'load'): 'seed', ('dream_store.py', 'acquire'): 'acquire', ('dream_store.py', 'assert_lease'): 'lease`

**`MINUTE_HEADROOM_RETRIES`** = `3`

**`CAPACITY_CALL_RETRIES`** = `5`

**`CAPACITY_RETRY_HEADROOM_SECONDS`** = `20`

**`PROVIDER_STOP_CODES`** = `frozenset({'dream_gateway_rejected', 'dream_gateway_failure'})`

**`MODEL_OUTPUT_STOP_CODES`** = `frozenset({'dream_response_truncated', 'dream_invalid_tool_calls'})`

**`BUDGET_STOP_CODES`** = `frozenset({'dream_input_token_budget', 'dream_daily_budget'})`

**`GATE_CONTENTION_BACKOFF_SECONDS`** = `(5, 15, 30, 60)`

**`GATE_CONTENTION_APPLY_HEADROOM_SECONDS`** = `20`

**`GATE_CONTENTION_RETRY_BUDGET_SECONDS`** = `sum(GATE_CONTENTION_BACKOFF_SECONDS) + GATE_CONTENTION_APPLY_HEADROOM_SECONDS + 1`

**`RETRYABLE_GATE_CONTENTION_MESSAGES`** = `frozenset({'another destructive operation owns the account gate', 'canonical mutation blocked by destructive operation',`

**`RESERVED_RECHECK_SECONDS`** = `30`

**`RESERVED_RECHECKS`** = `(PROBE_SECONDS + PROBE_TIMEOUT_SECONDS) // RESERVED_RECHECK_SECONDS + 1`

**`MIN_PASS_SECONDS`** = `600`


## Functions

### `cap_tail(staged, capped, outcomes)`

B5 shadow: work staged after the pass crossed the would-be cap, and how much of it applied.

### `material_tokens(material, current)`

Token ceiling by new material, never above today's size ceiling nor below the light budget.

### `async run_session(uid, seed, records, limits, *, turn = None, lease = None, caps = None, dry_run = False, timeout_seconds = PASS_TIMEOUT_SECONDS, bootstrap_tools = None, arms = None, budget_probe = None, judge = False)`

### `async run_pass(uid, *, caps = None, turn = None, trigger = 'schedule', canary = False, timeout_seconds = PASS_TIMEOUT_SECONDS, progress = None, dry_run = False, bootstrap_tools = None, judge = None)`

### `async drain(*, limit = 5000, sweep = None)`

Run due owners until the drain budget ends; ``sweep`` (optional) receives sweep telemetry.

A capacity wait retries the same owner, so ``results`` holds attempts;
``sweep['finals']`` holds each reached owner's last attempt for owner-level counts.

## Internal functions

### `_backlog_owed(uid)`

### `_log_pass_failure(exc, *, stage)`

### `_exception_chain(error)`

### `_retryable_gate_contention(error)`

### `async _sleep_gate_retry(seconds)`

### `_cheap_turn(staged, invoke)`

Bind one named cheap lane. Unset, VERIFY_LANE, or disagreeing lanes stay a no-op.

### `async _payoff_order(rows, page, sweep)`

Lever B2: shadow logs how far payoff ranking would move owners; serve uses it. Fails open.
