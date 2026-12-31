# `utils.stt.live_router`

<small>`utils/stt/live_router.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_router.py)</small>

Pure-memory cost selection and task-scoped connection target identity.

**`_TARGET_CIRCUITS_CAP`** = `64`

**`_CAPACITY_COOLDOWN_SECONDS`** = `5.0`

**`CAPABILITY_FAMILIES`** = `frozenset({'parakeet', 'modulate', 'soniox'})`

**`ESCAPE_RATE_SAMPLE_MINIMUM`** = `30`


## class `TargetEngineMismatch(RuntimeError)`

The family callback cannot construct the target the router selected.

## class `_TargetCircuitAdmissionRefused(ProviderCircuitBreaker)` *(internal)*

### `allow_request(self, *, max_probes: int = 1, force: bool = False) -> bool`

### `cooldown_elapsed(self) -> bool`

### `state(self) -> str`

`@property`

## Functions

### `capacity_available(target: Target) -> bool`

### `note_capacity_full(target_id: str) -> None`

### `capacity_refused_at(target: Target) -> float`

### `permission_reason(target: Target, uid: str | None, language: str | None, required_languages = (), engine_models: dict[str, str | None] | None = None, account_states = None) -> str | None`

Closed deny reason for one target, or None when dialing is permitted.

### `permitted_target(target: Target, uid: str | None, language: str | None, required_languages = (), engine_models: dict[str, str | None] | None = None, account_states = None) -> bool`

Hard permission for one target: engine, capability, ramp, account bench.

Config ramps and explicit capability restrictions withdraw a target for
every execution path, including static order and router faults. A UID-less
caller keeps legacy 100% routes but cannot claim a partial cohort.

### `note_failed_route(receiver, family: str | None) -> int`

### `engine_matches(target: Target, models: dict[str, str | None] | None) -> bool`

### `target_circuit(target: Target | None, default: ProviderCircuitBreaker | None = None) -> ProviderCircuitBreaker`

### `escape_admits(stages) -> bool`

Whether a stage may serve inside the availability escape.

A benched (stage-0) target is admitted only when no stage>0 target can
serve: the escape keeps the chain non-empty, it must not re-admit a
benched provider beside a healthy-but-trialling one (2026-10-20).

### `escape_lead_by_proven_rate(ordered, states)`

Keep a worse-failure-rate target from leading the availability escape.

2026-10-28: a freshly promoted 6.2% stage-25 modulate led a ~1% stage-5
soniox purely on stage order and then became sole primary. While any
stage-5+ candidate holds a trial-sized sample, the lead must be that
best-rate candidate unless the current lead is proven and no worse.
Targets below the sample minimum keep their stage order.

### `select(targets, states, uid, language, *, features = frozenset({'streaming'}), required_languages = (), recovery = None, decision = None)`

### `propose(health, configured_families, uid, language, static_primary, account_states = None, required_languages = (), engine_models = None, last_resorts = None, decision = None)`

Cost-ordered proposal. ``decision`` (optional dict) receives the
escape outcome and the gate states the proposal used.

## Internal functions

### `_family_supports(target: Target, language: str, engine_models: dict[str, str | None] | None) -> bool`

### `_circuit_identity(target: Target) -> str`
