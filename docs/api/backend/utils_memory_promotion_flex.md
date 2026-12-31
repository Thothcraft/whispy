# `utils.memory.promotion_flex`

<small>`utils/memory/promotion_flex.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/promotion_flex.py)</small>

One live switch for bounded OpenAI Flex routing in scheduled background work.

Once the owning jobs are deployed capable, operators can move every eligible
scheduled call between Flex and the legacy Standard path without a redeploy by
updating the single environment-scoped Firestore document for that stage.

The dev and prod jobs can share the customer Firestore project, so the control
document is deliberately stage-scoped. A missing, unsupported, or malformed
``OMI_ENV_STAGE`` fails closed to Standard rather than risking a cross-stage
toggle.

**`BACKGROUND_FLEX_CAPABLE_ENV`** = `'OMI_BACKGROUND_FLEX_CAPABLE'`

**`BACKGROUND_FLEX_CONTROL_COLLECTION`** = `'llm_runtime_controls'`

**`BACKGROUND_FLEX_CONTROL_DOCUMENT_PREFIX`** = `'background_flex'`

**`BACKGROUND_FLEX_TIMEOUT_SECONDS`** = `900.0`

**`BACKGROUND_FLEX_LEASE_SECONDS`** = `1200`

**`BACKGROUND_FLEX_JOB_BUDGET_SECONDS`** = `3600.0`

**`BACKGROUND_FLEX_JOB_SAFETY_SECONDS`** = `300.0`

**`MEMORY_PROMOTION_FLEX_LEASE_SECONDS`** = `BACKGROUND_FLEX_LEASE_SECONDS`

**`_TRANSIENT_FLEX_STATUS_CODES`** = `frozenset({408, 409, 429, 500, 502, 503, 504})`

**`_TRANSIENT_FLEX_EXCEPTION_NAMES`** = `frozenset({'APIConnectionError', 'APITimeoutError', 'InternalServerError', 'RateLimitError'})`


## class `PromotionFlexDeferred(RuntimeError)`

Flex could not serve now; durable scheduled work should retry later.

## class `PromotionFlexControlChanged(PromotionFlexDeferred)`

The shared live control changed while a Flex result was in flight.

## class `PromotionFlexControl`

Decorators: `dataclass(frozen=True)`

- **`enabled`** = `bool`
- **`generation`** = `int`

## class `_BackgroundFlexModel` *(internal)*

### `__init__(self, router: 'PromotionFlexRunRouter', *, uid: str, standard_feature: str, flex_feature: str, workload: str) -> None`

### `invoke(self, payload: Any) -> Any`

## class `PromotionFlexRunRouter`

Own one job run's snapshot of the shared background Flex switch.

### `__init__(self, *, db_client: Any, control_reader: Callable[..., PromotionFlexControl] = read_promotion_flex_control, flex_llm_factory: Callable[..., Any] = _get_gateway_flex_llm, monotonic: Callable[[], float] = time.monotonic, started_at: Optional[float] = None, force_enabled: bool = False) -> None`

### `llm_for_uid(self, uid: str, *, standard_feature: str, flex_feature: str, workload: str) -> Optional[Any]`

### `assert_control_current(self) -> None`

### `assert_result_current(self) -> None`

### `job_budget_fits(self) -> bool`

Whether one more Flex reservation still fits the one-hour job budget.

### `require_job_budget(self) -> None`

Stop in-UID TTL/outbox work when the same one-hour clock is gone.

### `invoke_flex(self, *, uid: str, payload: Any, standard_feature: str, flex_feature: str, workload: str) -> Any`

**Internal methods**

### `_read_current_control(self) -> PromotionFlexControl`

### `_is_transient_flex_error(exc: Exception) -> bool`

`@staticmethod`

## Functions

### `promotion_flex_capable() -> bool`

### `background_flex_control_path() -> Optional[str]`

Return the strict stage-scoped control document path.

Dev and prod intentionally use separate Firestore documents because their
jobs may read the same customer-data project. Other stages are not allowed
to read or write a live Flex switch; callers must use the Standard path.

### `read_promotion_flex_control(*, db_client: Any) -> PromotionFlexControl`

Read the strict shared control, failing safely to Standard.

## Internal functions

### `_get_gateway_flex_llm(feature: str, *, request_timeout: float) -> Any`

### `_standard_control() -> PromotionFlexControl`
