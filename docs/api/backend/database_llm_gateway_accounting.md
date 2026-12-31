# `database.llm_gateway_accounting`

<small>`database/llm_gateway_accounting.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/llm_gateway_accounting.py)</small>

Durable LLM-gateway accounting ledger writes.

The gateway is the producer, but Firestore is the canonical backend-owned
ledger. Events are immutable and idempotent by provider-attempt ID so retries
or process restarts cannot double-count a billed attempt.

Every newly persisted attempt with a user uid also increments a fail-open
hashed per-user-day rollup (``llm_gateway_user_days``) so the finops daily pull
can read one document per user-day instead of paging every attempt document.

Attempts without a uid (internal Jev, embedding and translation calls) skip
the rollup. They all landed on one ``{date}_anonymous`` document, ~97k
increments a day on a single Firestore document. No budget reader can ask for
it (each needs a uid), and the finops pull derives the anonymous bucket from
the attempts themselves. ``LLM_GATEWAY_ANONYMOUS_ROLLUP_SKIP=off`` is the kill
switch that restores the write.

**`ATTEMPTS_COLLECTION`** = `'llm_gateway_attempts'`

**`USER_DAYS_COLLECTION`** = `'llm_gateway_user_days'`

**`_UNATTRIBUTED`** = `'unattributed'`

**`_ANONYMOUS_UID_HASH`** = `'anonymous'`

**`_PROVIDER_COST_FIELDS`** = `{'openai': 'cost_openai', 'gemini': 'cost_gemini'}`

**`_OTHER_PROVIDER_COST_FIELD`** = `'cost_other_provider'`

**`ANONYMOUS_ROLLUP_SKIP_ENV`** = `'LLM_GATEWAY_ANONYMOUS_ROLLUP_SKIP'`

**`_OFF_VALUES`** = `frozenset({'off', 'false', '0', 'no', 'disabled'})`

**`USER_DAY_ROLLUPS_TOTAL`** = `Counter('llm_gateway_user_day_rollups_total', 'Per-user-day rollup writes after a new attempt, by bounded outcome', ['ou`


## Functions

### `anonymous_rollup_skipped() -> bool`

On unless the kill switch is set to an off word.

### `record_llm_gateway_attempt(event: Mapping[str, Any], *, firestore_client: Any | None = None) -> bool`

Create one immutable gateway attempt event.

Returns ``True`` for a new event and ``False`` for an already-persisted
attempt. No prompts, provider response bodies, or credentials are accepted
in the event schema constructed by the gateway.

## Internal functions

### `_subscription_tier(client: Any, uid: object) -> str`

### `_required_string(event: Mapping[str, Any], key: str) -> str`

### `_record_user_day_rollup(client: Any, data: Mapping[str, Any], shadow: Mapping[str, Any]) -> None`

Increment the hashed per-user-day rollup for one newly stored attempt.

Fail-open by contract: the immutable attempt document already carries the
canonical record, so a rollup failure is logged and never propagates. The
document id and fields hold only the finops ``sha256(uid)[:16]`` hash —
never a raw Firebase uid — and the ``date`` field keeps the per-day pull on
Firestore's automatic single-field index (no composite index required).

### `_hashed_uid(uid: object) -> str`

The finops ledger uid convention: sha256 prefix, or anonymous when absent.

### `_micro_usd(value: object) -> int`

Clamp and convert cost to a non-negative integer micro-USD.

Protects finops accounting ledgers from negative ledger decrements
and coerces float/numeric costs safely while rejecting booleans,
infinities, and NaN.

### `_platform(value: object) -> str`

### `_provider_cost_field(provider: object) -> str`

### `_feature_class(feature: object) -> str`

Mirror the finops ledger puller's per-user feature bucketing.
