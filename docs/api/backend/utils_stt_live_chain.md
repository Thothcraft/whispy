# `utils.stt.live_chain`

<small>`utils/stt/live_chain.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_chain.py)</small>

Configured live connection attempts; legacy routing stays in streaming.py.

**`_FAILURE_EVIDENCE_SECONDS`** = `60.0`


## class `RejectedStream(RuntimeError)`

### `__init__(self, reason: str)`

## class `LiveChainExhausted(RuntimeError)`

Every configured candidate was refused inside one dial — terminal for
the episode, so the owner latches exhaustion instead of redialing.

## class `ProviderChainUnavailable(RuntimeError)`

### `__init__(self, retry_after: int)`

## class `NoPermittedTarget(ProviderChainUnavailable)`

Every configured route is withdrawn by ramp, capability, or account bench.

## Functions

### `failure_reason(error: BaseException) -> str`

### `dial_failure_reason(error: BaseException) -> str`

Typed reason for a candidate dial that raised, never a metric bucket.

``RejectedStream`` carries our own refusal of the dial, so a reason the
live vocabulary cannot name (a selection sentinel raised through a nested
chain, any unclassified token) is our side of the fence, not the
provider's: it types as ``config_incomplete`` — censored for provider
evidence, exactly like the ``other`` bucket it replaces. The former
``default='other'`` here latched the fallback metric's bucket token onto
leg outcomes, so a Soniox leg death surfaced as ``reason=other`` on every
later failover hop (2026-10-22 P59: 0.5 -> 37.5/h on the live-tail
catch-up train 72936c9).

### `async connect_configured_chain(*, primary_service: STTService, connect_primary: Connect, callbacks: Mapping[STTService, Connect | None], failed: set[str], models: list[str], routing_uid: str | None = None, routing_language: str | None = None, routing_languages: tuple[str, ...] = (), routing_models: dict[str, str | None] | None = None, failed_targets: set[str] | None = None, _routing_static: bool = False, optional_handover: bool = False) -> tuple[STTSocket, STTService]`

## Internal functions

### `_connect_backoff_event(provider: str, event: str) -> None`

### `_connect_failures_before_shed() -> int`

### `_note_connect_result(*, failed_provider: str | None) -> None`

### `_safe_cost_stage(identity: str, language: str | None) -> int`

Gate stage for a static/shadow route; unknown state never blocks a retry.

### `async _allow_rescue_probe(circuit: ProviderCircuitBreaker, probes: int, deadline: float) -> bool`

Wait for another bounded recovery handshake instead of exhausting a burst.
