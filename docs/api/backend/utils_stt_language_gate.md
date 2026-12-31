# `utils.stt.language_gate`

<small>`utils/stt/language_gate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/language_gate.py)</small>

Self-hosted spoken-language gate (Parakeet `/v2/language`) for prerecorded and batch routing.

Shadow: runs beside the vendor probe and records agreement. On the prerecorded surface a
confident shadow verdict also stands in for the vendor probe
(STT_PRERECORDED_LANGUAGE_GATE_CONFIDENT_SKIP); otherwise routing is unchanged.
Enforced (cohort under STT_PRERECORDED_LANGUAGE_GATE_PERCENT): replaces the vendor
probe on the prerecorded or batch intake surface. The gate never sees recognizer
text. Any gate failure returns None and the caller keeps the vendor path, so an
unavailable gate can only cost money.

**`GATE_TIMEOUT`** = `httpx.Timeout(6, connect=2)`

**`_BUCKETS`** = `frozenset({'en', 'ja', 'zh', 'ko', 'vi', 'hi', 'ar', 'th'})`

**`SELF_REQUESTS`** = `Counter('omi_stt_language_gate_self_total', 'Self-hosted language gate calls', ['surface', 'outcome'])`

**`SHADOW`** = `Counter('omi_stt_language_gate_shadow_total', 'Self gate vs vendor probe on the same audio (routing unchanged)', ['surfa`

**`ENFORCED`** = `Counter('omi_stt_language_gate_enforced_total', 'Prerecorded and batch routes decided by the self gate; vendor_fallback `

**`CONFIDENT_SKIPS`** = `Counter('omi_stt_language_gate_confident_skip_total', 'Vendor LID probes skipped on a confident shadow verdict; audit = `


## class `SelfVerdict`

Decorators: `dataclass(frozen=True)`

- **`language`** = `str`
- **`language_probability`** = `float`
- **`p_supported`** = `float`
- **`audio_seconds`** = `float`

### `parakeet(self) -> bool`

`@property`

Re-derived here, not trusted from the service's `route`: both sides must agree.

## Functions

### `language_bucket(code: str | None) -> str`

### `self_detect(probe: bytes, *, surface: str) -> SelfVerdict | None`

One bounded call; no retries. `probe` is a WAV of at most 30 s.

### `enforced_for(cohort_key: str | bytes | None, probe: bytes) -> bool`

Stable cohort: the caller's key (uid) when supplied, else the audio itself.

### `record_shadow(surface: str, verdict: SelfVerdict | None, vendor) -> None`

`vendor` is the batch_language.LanguageDecision the route actually used.

### `record_confident_skip(surface: str, route: str) -> None`

### `record_enforced(surface: str, verdict: SelfVerdict | None) -> None`

## Internal functions

### `_duration_bucket(seconds: float | None) -> str`

### `_probability(value) -> float | None`
