# `utils.stt.stream_close`

<small>`utils/stt/stream_close.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/stream_close.py)</small>

Bounded counters for provider STT stream-close reasons.

Vendor error frames already carry a typed death reason. This module is the
closed label set those frames increment so budget/quota exhaustion is countable
without putting raw vendor messages on a metric label.

**`PROVIDER_BUDGET_EXHAUSTED`** = `'provider_budget_exhausted'`

**`PROVIDER_AUTH_REJECTED`** = `'provider_auth_rejected'`

**`PROVIDER_RATE_LIMITED`** = `'provider_rate_limited'`

**`ACCOUNT_REJECTION_REASONS`** = `frozenset({PROVIDER_BUDGET_EXHAUSTED, PROVIDER_AUTH_REJECTED})`

**`MODULATE_BUDGET_MARKERS`** = `('monthly usage limit', 'usage limit reached', 'quota exceeded', 'insufficient credits')`

**`STT_STREAM_CLOSE_PROVIDERS`** = `frozenset({'soniox', 'modulate', 'deepgram', 'parakeet'})`

**`STT_STREAM_CLOSE_REASONS`** = `frozenset({*ACCOUNT_REJECTION_REASONS, PROVIDER_RATE_LIMITED, 'soniox_idle_timeout', 'soniox_request_timeout', 'soniox_n`

**`DEFAULT_RETIRED_PROVIDERS`** = `'deepgram'`


## Functions

### `bounded_stream_close_provider(provider: str) -> str`

### `bounded_stream_close_reason(reason: Optional[str]) -> str`

### `initialize_stt_stream_close_children() -> None`

Publish every bounded provider/reason child at zero. Never raises.

Prometheus needs a scraped zero before the first close to observe its
increase. Include the provider fallback bucket, but never vendor strings.
Repeated initialization only touches children; it never resets counts.

### `record_stt_stream_close(*, provider: str, reason: Optional[str]) -> None`

Increment ``omi_stt_stream_close_total``. Never raises.

### `retired_stt_providers(env: Optional[Mapping[str, str]] = None) -> frozenset[str]`

Bounded read of the deployment's retired-provider config.

Retired means intentionally unfunded or decommissioned: the leg still
answers 402/serve errors, so per-provider budget and leg-error alerts must
exclude it or they fire forever. Values are bounded by the closed provider
vocabulary; unknown tokens are ignored (the metric label set stays closed).

### `publish_stt_provider_retired(env: Optional[Mapping[str, str]] = None) -> None`

Export ``omi_stt_provider_retired`` for every bounded provider. Never raises.

Sets 0/1 (not just 1) so the alert's ``unless`` join has a series for every
provider and an absent gauge stays visibly absent rather than silently
healthy. Re-readable: deploy-time config changes re-publish.
