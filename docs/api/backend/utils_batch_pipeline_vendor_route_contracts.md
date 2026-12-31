# `utils.batch_pipeline.vendor_route_contracts`

<small>`utils/batch_pipeline/vendor_route_contracts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/vendor_route_contracts.py)</small>

Frozen contracts for all-vendor batch routing (slice A). No IO, no behavior.

Four build slices code against this module; none of them may change a name,
field or rule here without a bus post naming the affected slice:

* B (route table + selection + rollout) reads ``RouteTableLadder`` and
  ``capable_options``, and owns ``select_route`` and the cohort gates.
* C (vendor health) implements ``VendorHealth.allows``.
* D (multi-vendor provider stage + failover) persists ``VendorAttempt``
  records under the ``check_new_attempt`` bounds and owns ``vendor_held``.
* E (GPU floor + capacity) sizes the floor that ``gpu_floor_percent`` feeds.

Capability stays code-owned in ``config.stt_provider_policy``: a table may only
order and price routes that policy admits on the ``prerecorded`` surface, so a
bad table degrades to today's routing, never to an unauthorized vendor. Prices,
caps, the GPU floor and quality rows are table values, never constants here.

Vendor speaker turns are kept on the provider payload unless the
``BATCH_VENDOR_SPEAKER_TURNS_ENABLED`` kill switch is off
(``provider_stt.vendor_turns``). The table's ``speaker_turns`` stays reserved
with the single value ``'discard'`` and is not read at runtime, so a later
per-route value needs no schema bump.

**`_NAMED_CLASSES`** = `frozenset({DEFAULT_CLASS, GPU_SUPPORTED_CLASS, GPU_UNSUPPORTED_CLASS})`

**`_LANGUAGE`** = `re.compile('[a-z]{2,3}|multi', re.ASCII)`

**`_TOKEN`** = `re.compile('[a-z0-9][a-z0-9._-]{0,39}', re.ASCII)`


## class `RouteTableInvalid(ValueError)`

A route table failed validation. Messages are fixed text, never config content.

## class `RouteConfig`

Per-route economics and limits. Every key is required; ``None`` is an explicit choice.

Decorators: `dataclass(frozen=True)`

- **`price_usd_per_audio_hour`** = `float | None`
- **`daily_audio_hours_cap`** = `float | None`
- **`monthly_budget_usd`** = `float | None`
- **`failover_only`** = `bool`
- **`speaker_turns`** = `str`
- **`KEYS`** = `ClassVar[frozenset[str]]`

### `from_dict(cls, route: str, raw: Any) -> 'RouteConfig'`

`@classmethod`

## class `RouteOption`

Decorators: `dataclass(frozen=True)`

- **`route`** = `RouteName`
- **`quality_tier`** = `QualityTier`
- **`quality_source`** = `str`
- **`KEYS`** = `ClassVar[frozenset[str]]`

### `from_dict(cls, raw: Any) -> 'RouteOption'`

`@classmethod`

## class `RouteRow`

Decorators: `dataclass(frozen=True)`

- **`language_class`** = `str`
- **`options`** = `tuple[RouteOption, ...]`
- **`KEYS`** = `ClassVar[frozenset[str]]`

### `from_dict(cls, raw: Any) -> 'RouteRow'`

`@classmethod`

## class `RouteTable`

Decorators: `dataclass(frozen=True)`

- **`schema_version`** = `int`
- **`table_version`** = `str`
- **`selection`** = `Selection`
- **`gpu_floor_percent`** = `float`
- **`routes`** = `Mapping[str, RouteConfig]`
- **`rows`** = `tuple[RouteRow, ...]`
- **`KEYS`** = `ClassVar[frozenset[str]]`

### `from_dict(cls, raw: Any) -> 'RouteTable'`

`@classmethod`

### `row_for(self, language: str | None) -> RouteRow`

Exact language row, else its capability class row, else ``*``.

## class `RouteTableLadder`

Configured -> last valid -> builtin. Process-local; one per process.

``None`` (unset or kill switch) is a deliberate choice and serves the builtin table without
touching last-valid. Anything else that fails validation serves the last valid table.

### `__init__(self) -> None`

### `resolve(self, raw: Any) -> tuple[RouteTable, VendorRouteTableOutcome]`

## class `VendorHealth(Protocol)`

``allows(service) -> (allowed, reason)``.

* Never raises and never blocks on the network (cached cross-pod state; a failed read
  degrades to process-local state, and only if that fails too returns
  ``(False, STATE_UNAVAILABLE)``: fail toward GPU or ``vendor_held``, never a dead vendor).
* ``(False, ...)`` means: mint no new intent for this service now. In-flight attempts finish.
* ``HALF_OPEN_PROBE`` is ``(True, ...)`` for exactly the probe the breaker admits.
* Reaching a daily audio-hour cap or monthly budget is ``(False, DAILY_CAP_REACHED |
  MONTHLY_BUDGET_REACHED)``: unhealthy, never an error.
* ``gpu`` is always ``(True, HEALTHY)``: GPU capacity is the ring's wait, not health.

### `allows(self, service: str) -> tuple[bool, VendorHealthReason]`

## class `AlwaysHealthy`

Stand-in for slices B and D until slice C lands.

### `allows(self, service: str) -> tuple[bool, VendorHealthReason]`

## class `VendorAttempt`

One vendor call on one unit; ``provider_attempts[i]`` on the job document.

Redelivery of an attempt reconciles only its own token's deterministic result object. A
settled attempt never settles again: a late result for a settled non-success attempt is
ignored and counted (``..._vendor_late_results_total{outcome='ignored'}``), never merged.

Decorators: `dataclass(frozen=True)`

- **`attempt`** = `int`
- **`service`** = `str`
- **`token`** = `str`
- **`privacy_generation`** = `int | None`
- **`started_at`** = `float`
- **`table_version`** = `str`
- **`outcome`** = `VendorAttemptOutcome`
- **`settled_at`** = `float | None`
- **`audio_seconds`** = `float`

### `billable(self) -> bool`

`@property`

### `to_dict(self) -> dict`

### `from_dict(cls, raw: Mapping[str, Any]) -> 'VendorAttempt'`

`@classmethod`

## class `AttemptRefused(ValueError)`

``check_new_attempt`` refused a mint. Fixed messages; the stage defers or holds instead.

## class `VendorHold`

Decorators: `dataclass(frozen=True)`

- **`reason`** = `VendorHoldReason`
- **`held_at`** = `float`
- **`redrive_at`** = `float`
- **`redrives`** = `int`
- **`waiting_for`** = `tuple[str, ...]`

### `to_dict(self) -> dict`

### `from_dict(cls, raw: Mapping[str, Any]) -> 'VendorHold'`

`@classmethod`

## Functions

### `normalized_language(language: str | None) -> str`

The language key selection uses: unknown is ``multi``, as ``provider_stt_admission.resolve_route``.

### `route_capable(route: str, language: str | None) -> bool`

Code-owned capability: GPU iff deployed Parakeet serves it; a vendor iff policy admits it.

Vendors identify the language themselves (Modulate auto-detect, Soniox unified model), so
vendor capability is surface admission only; tables narrow it per language class.

Soniox is not admitted on ``prerecorded`` today (only ``streaming`` and ``held_recovery``), so
it is never capable here and failover has no Soniox candidate until slice D adds that
admission to ``config.stt_provider_policy`` alongside its prerecorded adapter. That
reviewed policy change, not a table edit, is what enables Soniox failover.

### `capable_options(table: RouteTable, language: str | None) -> tuple[RouteOption, ...]`

The row's options that code-owned capability admits, in row order. Empty means no route.

Selection (slice B) applies health, price, failover-only and the GPU floor to this set; it
must never consider an option outside it.

### `check_new_attempt(attempts: list[VendorAttempt], service: str) -> int`

Return the next attempt number for ``service`` or raise ``AttemptRefused``.

Slice D calls this inside the same transaction as the CAS that mints the intent.

### `is_vendor_policy_hold(job: Mapping[str, Any], now: float, *, redrive_seconds: float, stale_grace_seconds: float) -> bool`

True for a live, consistent ``vendor_held`` unit: guards exclude it like an allowance hold.

``redrive_seconds`` and ``stale_grace_seconds`` are the runtime values of
``BATCH_VENDOR_HELD_REDRIVE_SECONDS`` and ``BATCH_VENDOR_HELD_STALE_GRACE_SECONDS``.
Malformed hold or attempt data is not a policy hold (the guard measures it).

## Internal functions

### `_finite(value: Any, *, upper: float | None = None, allow_none: bool = False) -> float | None`

### `_exact_keys(raw: Any, keys: frozenset[str], what: str) -> Mapping[str, Any]`
