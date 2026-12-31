# `utils.llm.gateway_error_contract`

<small>`utils/llm/gateway_error_contract.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/gateway_error_contract.py)</small>

Privacy-safe gateway failure details consumed at backend composition boundaries.

**`BYOK_RATE_LIMIT_FAILURE_CLASS`** = `'byok_rate_limit'`

**`BYOK_QUOTA_FAILURE_CLASS`** = `'byok_quota'`

**`BYOK_INVALID_KEY_FAILURE_CLASS`** = `'byok_invalid_key'`

**`GATEWAY_CREDENTIAL_FAILURE_CODE`** = `'credential_failure'`

**`BYOK_RATE_LIMIT_ERROR_DETAIL`** = `{'code': BYOK_RATE_LIMIT_FAILURE_CLASS, 'message': 'The configured provider account is rate limited. Please retry later `

**`BYOK_QUOTA_ERROR_DETAIL`** = `{'code': BYOK_QUOTA_FAILURE_CLASS, 'message': 'The configured provider account is out of credit or quota. Please top up `

**`BYOK_INVALID_KEY_ERROR_DETAIL`** = `{'code': BYOK_INVALID_KEY_FAILURE_CLASS, 'message': 'The configured provider account rejected the API key. Please update`

**`_ANTHROPIC_QUOTA_EXHAUSTED_MARKERS`** = `('credit balance is too low', 'reached your specified api usage limits')`

**`_OPENROUTER_CREDIT_EXHAUSTED_MARKERS`** = `('requires more credits', 'openrouter_credits')`

**`_OPENAI_QUOTA_EXHAUSTED_MARKERS`** = `('insufficient_quota', 'you exceeded your current quota')`

**`_INVALID_KEY_MARKERS`** = `('invalid api key', 'invalid_api_key', 'incorrect api key', 'invalid x-api-key', 'api key not valid', 'no auth credentia`

**`_OPENROUTER_RATE_LIMIT_SOURCES`** = `frozenset({'requester_rates', 'free-tier_rates', 'provider_rates'})`

**`_GEMINI_PREPAYMENT_DEPLETED_MARKER`** = `'prepayment credits are depleted'`

**`_BYOK_ACCOUNT_STATE_FAILURE_CLASSES`** = `frozenset({BYOK_RATE_LIMIT_FAILURE_CLASS, BYOK_QUOTA_FAILURE_CLASS, BYOK_INVALID_KEY_FAILURE_CLASS})`

**`GENERIC_CONVERSATION_PROCESSING_ERROR_DETAIL`** = `'Error processing conversation, please try again later'`

**`RETRYABLE_CONVERSATION_PROCESSING_ERROR_CODE`** = `'conversation_processing_retryable'`

**`RETRYABLE_CONVERSATION_PROCESSING_ERROR_DETAIL`** = `{'code': RETRYABLE_CONVERSATION_PROCESSING_ERROR_CODE, 'message': 'Conversation processing is temporarily unavailable. P`

**`RETRYABLE_CONVERSATION_PROCESSING_RETRY_AFTER_SECONDS`** = `'2'`

**`RETRYABLE_PROVIDER_FAILURE_SWITCH`** = `'CONVERSATION_PROCESSING_RETRYABLE_PROVIDER_FAILURE_ENABLED'`


## class `ByokProviderFailure(NamedTuple)`

A provider failure raised on the user's own key, safe to name in logs.

- **`failure_class`** = `str`
- **`provider`** = `str`

## Functions

### `is_byok_rate_limit_gateway_error(error: BaseException) -> bool`

Return whether ``error`` is the gateway's typed BYOK rate-limit failure.

Gateway code may be raised directly in in-process tests, while production
callers receive either the gateway's OpenAI-compatible error envelope or
its unwrapped ``error`` member through the SDK. Require both the credential
error code and the explicit failure class so generic provider 429s and other
BYOK credential failures remain distinct.

### `classify_byok_provider_failure(error: BaseException) -> ByokProviderFailure | None`

Classify a provider failure raised on the user's own (BYOK) key.

The gateway answers BYOK account states with its ``credential_failure``
classes (``byok_quota``/``byok_rate_limit`` as throttled 429s, ``byok_auth``
as 401); those carry the BYOK verdict themselves. Direct-lane providers
raise plain SDK errors, so those are only classified when the marker
identifies the account state (credit/quota/usage-limit or a rejected key)
AND the current request runs on the user's validated key for that provider.
Everything else — including the same provider error on Omi's server-paid
key — returns None and keeps the generic server-fault response and logging.

### `is_byok_quota_error(error: BaseException) -> bool`

Return whether ``error`` reports the caller's own BYOK provider account
being out of credit or quota.

The gateway answers that account state with its ``byok_quota`` credential
failure class (HTTP 429, in ``_THROTTLED_FAILURE_CLASSES``), while direct
Anthropic BYOK raises the SDK's ``BadRequestError`` for an exhausted
prepaid balance or usage limit and direct OpenRouter/OpenAI BYOK answers
402/429 when the account's credits cannot cover the request, and direct
Gemini BYOK (AI Studio's OpenAI-compatible endpoint) answers 402 when the
account's prepayment credits are depleted. All are
account state only the user can fix on their own key; every other request
shape keeps the generic response.

### `byok_failure_class_of(error: BaseException) -> str | None`

Return the byok failure class an already-mapped exception carries.

``conversation_processing_http_exception`` answers byok failures as typed
HTTPExceptions whose detail ``code`` is the failure class; wrappers
(finalization, background tasks) re-raise them as their cause. This reads
that verdict back without re-classifying, for severity decisions upstream.

### `is_byok_account_state_http_exception(error: BaseException) -> bool`

Return whether ``error`` is the typed BYOK account-state response that
``conversation_processing_http_exception`` raises for a rate-limited or
spent provider account, or a rejected provider key.

Lifecycle owners wrapping the composition boundary use it to log the halt
by its bounded class: the boundary already logged it, and a traceback there
would re-emit the chained provider error body for account state only the
user can fix.

### `is_retryable_processing_http_exception(error: BaseException) -> bool`

Return whether ``error`` is the typed retryable response this boundary raises.

Lifecycle owners wrapping the composition boundary use it to log a transient
provider halt by its bounded class: the boundary already logged it, and a
traceback there would re-emit the chained provider error body.

### `is_retryable_provider_failure(error: BaseException) -> bool`

Whether a provider/transport failure can use the synchronous retry contract.

### `retryable_provider_failure_answer_enabled() -> bool`

Kill switch for the retryable provider-failure answer. Default on.

Unset, blank and unknown values keep the reviewed behavior; only an explicit
false token restores the previous generic 500. The conversation stays
recoverable either way — the admission guard owns the rollback.

### `conversation_processing_http_exception(error: BaseException, *, route: str = 'conversation_processing') -> HTTPException`

Map a processing failure to the existing safe HTTP contract.

The caller is the authoritative conversation composition boundary. A
provider failure on the user's own key answers the typed detail (429 for
quota/rate-limit/invalid-key account states) and logs one structured
WARNING line, so severity>=ERROR keeps counting only Omi-side faults.
A transient provider/transport fault (timeout, dropped connection, 429/5xx)
answers the explicit retryable contract (503 + Retry-After) and logs one
bounded WARNING: the conversation is preserved and the caller retries, so
the timeout class never surfaces as an unhandled processing 500.
Every other exception retains the existing generic response and a
privacy-safe log entry.

## Internal functions

### `_string_value(value: object) -> str | None`

### `_bounded_error_text(error: BaseException) -> str`

Message text used only for class matching, never for logging or responses.

### `_lowered_error_text(error: BaseException) -> str`

### `_byok_key_in_use(provider: str) -> bool`

Whether the current request carries the user's validated key for *provider*.

Only validated keys reach provider clients (the middleware and the pusher
finalization boundary install them), so this is the authoritative
"the failing request ran on the user's own key" signal. Without it, the
same provider error raised on Omi's server-paid key must stay a loud
server fault.

### `_openrouter_limit_source(error: BaseException) -> str | None`

### `_log_byok_provider_failure(failure: ByokProviderFailure, route: str) -> None`

One structured WARNING line; never ERROR, never a traceback, no uid, no key material.
