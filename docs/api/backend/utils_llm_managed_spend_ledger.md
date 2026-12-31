# `utils.llm.managed_spend_ledger`

<small>`utils/llm/managed_spend_ledger.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/managed_spend_ledger.py)</small>

Ledger rows for managed model spend that bypasses the LLM gateway.

The gateway writes one immutable row per provider attempt to the Firestore
collection ``llm_gateway_attempts`` (``database.llm_gateway_accounting``). Two
backend surfaces call providers directly and were invisible to that ledger:

* ``routers/desktop_proxy.py`` — direct Vertex / AI Studio Gemini calls that do
  not hop the gateway (BYOK, batch embeddings, ``FEATURE_MODE=off``).
* ``routers/omni_relay.py`` — the legacy realtime WebSocket relay.

This module lets those surfaces record the same event shape into the same
collection, so "managed spend for uid X grouped by feature" is one query
regardless of which door the call went through. It builds the event with the
gateway's own ``build_accounting_event`` and persists it with the gateway's own
DB helper; there is no second ledger.

Rules, matching ``llm_gateway.gateway.accounting_sink``:

* Gated by ``LLM_GATEWAY_ACCOUNTING_ENABLED`` on the serving identity, read at
  call time. Off means no write and no error.
* Best-effort and bounded: a write never delays or fails the model call, is
  given one timeout, and pending writes are capped so a Firestore outage cannot
  grow the process without bound.
* Bounded metadata only: no prompts, provider payloads, headers, or keys.

**`ACCOUNTING_ENABLED_ENV_VAR`** = `'LLM_GATEWAY_ACCOUNTING_ENABLED'`

**`ACCOUNTING_WRITE_TIMEOUT_SECONDS_ENV_VAR`** = `'LLM_GATEWAY_ACCOUNTING_WRITE_TIMEOUT_SECONDS'`

**`ACCOUNTING_MAX_PENDING_TRACES_ENV_VAR`** = `'LLM_GATEWAY_ACCOUNTING_MAX_PENDING_TRACES'`

**`DEFAULT_ACCOUNTING_WRITE_TIMEOUT_SECONDS`** = `1.0`

**`DEFAULT_ACCOUNTING_MAX_PENDING_TRACES`** = `1000`

**`DESKTOP_PROXY_CALLER`** = `'desktop_proxy'`

**`OMNI_RELAY_CALLER`** = `'omni_relay'`

**`DESKTOP_REALTIME_FEATURE`** = `'desktop_chat_realtime'`

**`_LEDGER_WORKERS`** = `2`


## class `ManagedAttempt`

One provider attempt made outside the gateway, in ledger terms.

Decorators: `dataclass(frozen=True)`

- **`request_id`** = `str`
- **`caller`** = `str`
- **`user_uid`** = `str | None`
- **`feature`** = `str`
- **`api_surface`** = `str`
- **`payer`** = `str`
- **`provider`** = `str`
- **`configured_model`** = `str`
- **`outcome`** = `str`
- **`app_platform`** = `str | None`
- **`product_lane`** = `str | None`
- **`client_platform`** = `str | None`
- **`route_artifact_id`** = `str | None`
- **`error_class`** = `str`
- **`retry_ordinal`** = `int`
- **`fallback_reason`** = `str | None`
- **`metadata`** = `ProviderResponseMetadata | None`
- **`usage_status`** = `UsageStatus | None`
- **`priced`** = `PricedUsage | None`
- **`invocation_id`** = `str | None`
- **`ordinal`** = `int`

## Functions

### `build_managed_attempt_event(attempt: ManagedAttempt) -> AccountingEvent`

The exact ledger event the gateway would write for this attempt.

### `record_managed_attempt(attempt: ManagedAttempt, *, firestore_client: Any | None = None) -> bool`

Synchronously persist one attempt. Raises on failure; callers decide the policy.

The customer data plane is the target: the ledger snapshots the user's
subscription tier from ``users/{uid}``, and on desktop-backend that document
lives in the customer project, not the compute project.

### `schedule_managed_attempt(attempt: ManagedAttempt) -> bool`

Best-effort background persist. Returns whether a write was scheduled.

Never raises and never blocks the caller. Returns ``False`` when accounting
is disabled, when the pending-write cap is reached, or when there is no
running event loop to own the write. The cap counts Firestore calls that
have not returned yet, not asyncio wrappers, so it bounds real work.

### `async drain_pending_writes() -> None`

Give scheduled writes one configured timeout during orderly shutdown (and tests).

### `async shutdown_managed_spend_ledger() -> None`

Drain accepted writes and close the private executor for app shutdown.

The executor is detached before shutdown so a later in-process app/test
lifespan can lazily create a fresh pool. Already-running writes are not
cancelled after the bounded drain; they retain the best-effort ledger
contract while no new work is accepted by the retired pool.

### `accounting_enabled() -> bool`

### `accounting_write_timeout_seconds() -> float`

### `accounting_max_pending_traces() -> int`

## Internal functions

### `_get_ledger_executor() -> ThreadPoolExecutor`

### `_discard_pending_write(future: Future[bool]) -> None`

### `async _observe(attempt: ManagedAttempt, future: 'asyncio.Future[bool]') -> None`

Log a slow or failed write. The write itself is neither cancelled nor awaited on the request path.
