# `utils.stt.batch_language`

<small>`utils/stt/batch_language.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/batch_language.py)</small>

Independent, bounded audio LID before unknown-language Parakeet selection.

API contract: https://docs.modulate.ai/api-reference/language-detection/batch
No recognizer text participates in the decision. Errors/uncertainty stay multilingual.

**`MAX_PROBE_SECONDS`** = `30`

**`MAX_DOWNLOAD_BYTES`** = `2 * 1024 * 1024`

**`MIN_CONFIDENCE`** = `MIN_AUDIO_LID_CONFIDENCE`

**`LID_URL`** = `'https://platform.modulate.ai/api/velma-2-language-detection-batch'`

**`DETECTIONS`** = `Counter('omi_batch_pipeline_language_detection_total', 'Independent audio LID routing', ['detected_language', 'decision'`

**`PROBE_SECONDS`** = `Counter('omi_batch_pipeline_language_probe_audio_seconds_total', 'Bounded paid audio LID samples', ['outcome'])`

**`PROBE_OUTCOMES`** = `Counter('omi_batch_pipeline_language_probe_total', 'One outcome per LID probe call', ['outcome'])`

**`VENDOR_OUTAGE_OUTCOMES`** = `frozenset({'breaker_open', 'quota', 'timeout', 'transport', 'http_5xx', 'http_4xx', 'invalid_response', 'error'})`

**`OUTAGE_FALLBACKS`** = `Counter('omi_batch_pipeline_language_outage_fallback_total', 'Vendor LID unusable: self-LID verdict used, or none safe (`

**`CONFIDENT_SKIP_AUDIT_PERCENT`** = `5`


## class `LanguageDecision`

Decorators: `dataclass(frozen=True)`

- **`language`** = `str`
- **`confidence`** = `float`
- **`evidence`** = `str`
- **`probe_seconds`** = `float | None`

### `parakeet_safe(self)`

`@property`

## Functions

### `probe_wav(audio: bytes, *, sample_rate = 16000, channels = 1, encoding = None) -> tuple[bytes, float]`

At most 30 seconds leave this process, even for multi-hour recordings.

### `detect(audio: bytes, *, before_probe = None, outcome_sink: list | None = None, **audio_options) -> LanguageDecision`

One cheap classification request; no client retries or content logging.

``outcome_sink`` receives the closed probe outcome, so a caller can tell a vendor outage
from an uncertain answer without a second request.

### `self_language_class(audio: bytes, *, before_probe = None) -> str`

The self gate's top-1 capability for one bounded window of speech, or 'unavailable'.

A continuity check on speech after a vendor-admitted sample, never admission by itself. On
prerecorded shadow (24 h, probes >= 10 s), the P(supported) floor refused 62% of probes the
vendor called Parakeet-safe; the top-1 named an unsupported language on 3.6% of those and on
~85% of probes the vendor called an unsupported language.

### `compare_shadow_pair(audio: bytes, *, before_call, surface = 'batch_shadow') -> bool`

Compare identical bounded audio without consulting enforcement or selecting a route.

Each call needs a fresh privacy/funding check. A caller must already hold a
durable, at-most-once fleet probe reservation. No recognizer is invoked.

### `resolve_language(language, audio: bytes, *, before_probe = None, before_self_probe = None, surface = 'prerecorded', cohort_key = None, confident_skip = False, **audio_options) -> LanguageDecision`

### `select_decision(language, decision, selector)`

### `resolve_file(language, path, *, selector, before_probe = None, cohort_key = None)`

Return the final provider before a sync segment's dispatch/accounting.

### `probe_wav_from_reader(source)`

### `resolve_url(language, url, *, selector)`

## Internal functions

### `_finite_number(value) -> bool`

### `_probe_failure_outcome(exc: BaseException) -> str`

### `_detect(audio: bytes, *, before_probe = None, **audio_options) -> tuple[LanguageDecision, str]`

### `_self_gate(audio: bytes, surface: str, cohort_key, audio_options, *, before_probe = None) -> tuple[bool, language_gate.SelfVerdict | None]`

(enforced, verdict), using the shared percentage cohort on every intake surface.

### `_self_verdict(probe: bytes, probe_seconds: float, surface: str, *, before_probe = None)`

One self-hosted classification of already-bounded probe audio, or None.

### `_outage_fallback(audio, surface, audio_options, verdict, *, before_probe = None) -> LanguageDecision | None`

The vendor probe is down: use the self-hosted gate's verdict under its own confidence floor.

The smallest proven route (vroute-d, David 11-01: LID must survive a Modulate outage): the same
model, floor and evidence an enforced gate cohort uses, consulted only when the vendor answer
is unusable. An unsafe or missing verdict keeps today's 'und' (held for recovery, never a guess).
``BATCH_VENDOR_FAILOVER_ENABLED=false`` restores vendor-only LID.

### `_self_decision(verdict: language_gate.SelfVerdict) -> LanguageDecision`

### `_confident_skip_audited(audio: bytes) -> bool`

### `_confident_skip_route(verdict: language_gate.SelfVerdict | None) -> str | None`

The route a confident shadow verdict decides on its own, or None to ask the vendor.

Legacy sync segments only (resolve_file): the disagreement rate below was measured there, and
sampled batch admission requires vendor audio_lid evidence. A self-parakeet verdict clears the
enforced gate's floor (prod shadow 24 h to 11-02 04:55Z: the vendor called 0.07% of them an
unsupported language at >= 0.9). An unsupported top-1 can only move speech to the multilingual
route. Anything in between keeps the vendor probe.
