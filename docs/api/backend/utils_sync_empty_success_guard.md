# `utils.sync.empty_success_guard`

<small>`utils/sync/empty_success_guard.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/empty_success_guard.py)</small>

Speech-positive zero-word sync segments must not settle as silence after a degraded chain.

Prod runs ``SYNC_EMPTY_MULTILINGUAL_RECOVERY_ENABLED=false``, so the strict-VAD
multilingual recovery never runs and a double-empty segment is recorded as
``expected_silence`` with no error — the job completes with zero words even when
the audio is speech and the provider chain was failing (2026-10-23 staging soak:
Parakeet blackholed, Modulate credit-starved at language detection, every
speech-positive unit completed empty).

This guard runs the same free strict local VAD at that silence decision. When
the audio carries at least ``LONG_SPEECH_HANDOFF_SECONDS`` of speech AND the
chain that produced the empty was degraded — a provider-class failure already
recorded for this job (durable across Cloud Tasks retries and instances), this
segment's own swallowed LID probe failure, or a credit/auth refusal in the
vendor guard — the segment fails with the existing retryable
``empty_unexpected`` outcome instead of completing as silence. Genuine
silence, short speech, and healthy-chain empties keep today's behavior.

**`CREDIT_AUTH`** = `'credit_auth'`

**`PROVIDER_ERROR`** = `'provider_error'`

**`PRIOR_PROVIDER_FAILURE_TAG`** = `'prior_provider_failure'`

**`PROVIDER_CLASS_OUTCOMES`** = `frozenset(('upstream_error', 'timeout', 'provider_budget_exhausted', 'empty_unexpected'))`

**`GUARD_TOTAL`** = `OMI_SYNC_EMPTY_SUCCESS_GUARD_TOTAL`

**`HELD_PROVIDER_ERROR`** = `'held_provider_error'`

**`HELD_CREDIT_AUTH`** = `'held_credit_auth'`

**`SILENCE_CONFIRMED`** = `'silence_confirmed'`

**`SPEECH_BELOW_THRESHOLD`** = `'speech_below_threshold'`

**`INSPECTION_UNAVAILABLE`** = `'inspection_unavailable'`

**`GUARD_DISABLED`** = `'guard_disabled'`

**`SPEECH_POSITIVE_HEALTHY_CHAIN`** = `'speech_positive_healthy_chain'`

**`REASONS`** = `frozenset({HELD_PROVIDER_ERROR, HELD_CREDIT_AUTH, SILENCE_CONFIRMED, SPEECH_BELOW_THRESHOLD, INSPECTION_UNAVAILABLE, GUA`


## Functions

### `enabled() -> bool`

### `chain_degradation(job_id: str | None) -> str | None`

The strongest degradation signal for this unit's chain.

Credit/auth outranks a generic provider error: an out-of-credits refusal is
deterministic until the account is funded, and both the vendor guard's
recorded refusals and the typed budget failures carry it. The per-job
marker follows: some segment of this job ended in a provider-class failure,
on this or a prior Cloud Tasks attempt, on this or another instance. The
dispatch note is last: this segment's own swallowed LID probe failure.

### `settle(path: str, *, provider: str, job_id: str | None = None) -> tuple[bool, str]`

Decide a zero-word segment's disposition before it is recorded as silence.

Returns ``(held, reason)``. ``held`` means the caller must fail the segment
with the retryable ``empty_unexpected`` outcome instead of recording
``expected_silence``. Never raises for audio or VAD problems: an inspection
failure keeps today's silence behavior and is counted.

## Internal functions

### `_job_prior_provider_failure(job_id: str) -> bool`

Strict bool: a stubbed or unreadable marker never degrades a chain.

### `_settled(provider: str, reason: str, *, held: bool) -> tuple[bool, str]`
