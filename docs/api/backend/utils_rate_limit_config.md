# `utils.rate_limit_config`

<small>`utils/rate_limit_config.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/rate_limit_config.py)</small>

Simple per-UID rate limiting config.

Each policy defines (max_requests, window_seconds). One window per policy —
no multi-tier caps. Fair use already handles budget enforcement; this layer
prevents abuse and protects backend resources.

Tuning knobs:
    RATE_LIMIT_BOOST: float multiplier on all limits (default 1.0).
        Set > 1.0 during events to relax limits, < 1.0 to tighten.
        Read from env var RATE_LIMIT_BOOST at startup.

    RATE_LIMIT_SHADOW: defaults OFF (enforcement/429 rejections). Set env var
        RATE_LIMIT_SHADOW_MODE=true to revert to shadow/log-only mode.

    RATE_LIMIT_BOOST_EXEMPT: comma-separated policy names that RATE_LIMIT_BOOST
        must NOT multiply. A boost sized for "relax everything during an event"
        also relaxes the few policies whose base limit is the whole point of the
        policy — a cap chosen to stop a client hot loop is not something an
        event boost should widen 100x. Those policies are listed here and always
        serve their base limit.

        Default: "action_items:list,action_items:list_hot_client". Read from env
        at startup, so the exemption is operator-escapable without a code change:
        set RATE_LIMIT_BOOST_EXEMPT="" to put every policy back under the boost.
        Unknown names are ignored (a typo must not take the process down).

    ACTION_ITEMS_LIST_HOT_CLIENT_MAX: requests per 60s that one uid may make to
        GET /v1/action-items *from a hot-loop client class* (see
        utils/action_items_list_guard.py). This is a second, stricter ceiling
        that composes with action_items:list rather than replacing it: every
        client keeps the 12/min cap, and a client identified as the stale
        polling build additionally may not exceed this number. Default 4.
        Set to 0 to disable the extra ceiling (the rollback).

Redis efficiency:
    Each check = 1 Lua script call (atomic INCR + TTL check).
    Multi-instance safe — all state in Redis, no in-process caching.

**`_BOOST_EXEMPT_DEFAULT`** = `'storefront:plans,import:upload,action_items:list,action_items:list_hot_client,static_map:get,dev:memories,dev:memories_`


## Functions

### `get_effective_limit(policy_name: str, boost: float | None = None) -> tuple[int, int]`

Return (effective_max_requests, window_seconds) with boost applied.

Policies in BOOST_EXEMPT_POLICIES ignore the boost entirely — including an
explicitly passed ``boost`` — and always return their base limit. The point
of exempting a policy is that its number is a decision, not a default.

## Internal functions

### `_hot_client_max() -> int`

Base per-minute ceiling for the hot-loop list client class.

Read once at import like every other policy number. Invalid input falls back
to the default rather than raising: a typo in an env var must not refuse to
start the process, and this is a cost control, not a correctness control.
