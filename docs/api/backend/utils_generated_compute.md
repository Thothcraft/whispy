# `utils.generated_compute`

<small>`utils/generated_compute.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/generated_compute.py)</small>

Budget-only admission for user-owned generated and background work.

Do not use full plan authorization here: existing entrypoints retain their plan
policy when only funded-budget enforcement is enabled. The funded-processing
module owns allowance reads/caching and deliberately ignores request BYOK.

**`_P`** = `ParamSpec('_P')`

**`_T`** = `TypeVar('_T')`

**`_LLM_PROVIDERS`** = `('openai', 'openrouter', 'gemini', 'anthropic')`


## Functions

### `generated_compute_allowed(uid: str | None, feature: str, *, allow_byok: bool = True, provider: str | None = None, firestore_client: Any = None) -> bool`

Check funded availability, exempting only an actual validated LLM key.

``provider`` pins direct-provider calls; feature-routed get_llm can select
any of its supported customer-key providers. Images and other calls that
never forward customer keys must set ``allow_byok=False``. Validation must
belong to this UID, so a copied background context cannot fund another user.
Both switches off returns before identity, keys, plan or allowance reads.

### `validated_llm_byok(uid: str | None, *, provider: str | None = None) -> bool`

This request carries this UID's validated key for an LLM provider (``provider`` pins one).

### `require_generated_compute(uid: str | None, feature: str, *, allow_byok: bool = True, provider: str | None = None, firestore_client: Any = None) -> None`

Authenticated interactive admission; call before writes/fallback catches.

### `current_compute_uid(uid: str | None = None) -> str | None`

Resolve explicit, metering-scope or authenticated request ownership.

### `current_generated_compute_allowed(feature: str, *, allow_byok: bool = True) -> bool`

### `require_current_generated_compute(feature: str, *, uid: str | None = None, provider: str | None = None, allow_byok: bool = True) -> None`

### `generated_compute_scope(uid: str) -> Iterator[None]`

`@contextmanager`

Supply worker ownership without changing flag-off metering or prompts.

### `generated_compute_scoped(function: Callable[Concatenate[str, _P], _T]) -> Callable[Concatenate[str, _P], _T]`

Bind a sync background entrypoint's first argument (UID) for model calls.
