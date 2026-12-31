# `utils.llm.realtime_usage`

<small>`utils/llm/realtime_usage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/realtime_usage.py)</small>

Realtime-voice usage: response lifecycle on the provider-native wire, and modality pricing.

Two provider protocols reach Omi's realtime surfaces — OpenAI Realtime and
Gemini Live. Both are opaque to the relay that carries them, so the only way to
attribute a session's spend is to recognise the provider's own lifecycle and
usage events in the frames flowing back to the client.

OpenAI
    ``response.created`` opens a response (several may be open at once —
    out-of-band responses, barge-in); ``response.done`` closes the one it names
    with a final ``usage`` block and a ``status``: completed, cancelled (with
    ``status_details.reason`` — ``turn_detected`` is the server's own barge-in),
    incomplete, or failed. Each response is one ledger row.

Gemini
    ``usageMetadata`` is the tokens the *session* has used so far (Google's Live
    reference; the Windows client documents the same). A turn's usage is the
    field-wise delta from the previous block; a field that goes down is a
    provider-side reset and counts absolute. ``serverContent.turnComplete``
    closes a turn; because ``usageMetadata`` is an independent optional field
    that may trail the boundary, a completed turn is held until the next server
    activity (or the session end) so trailing usage folds into it. Model output
    (``modelTurn``) or ``interrupted`` marks a turn in flight, so a disconnect
    mid-turn still records the attempt.

Pricing is per provider *model* and per modality (text / audio / image), with
cached input priced at the cached rate and subtracted from the modality it was
counted in — cached tokens are a subset of input on both protocols. A row is
priced only when the provider reported the modality split (and the cached
split when there is more than one input modality); an aggregate-only usage
block, an unknown model, or tool-use prompt tokens (priced differently and
undocumented for Live) leave the row ``unpriced`` rather than guessed. Rates
are integers in micro-USD per million tokens and cost rounds half-up, like the
gateway's rate cards; the YAML cards cannot express modality rates.

Pure module: no I/O, no clients, safe to import anywhere. Every public entry
point is total over untrusted frame content: malformed input yields nothing,
never an exception.

**`OPENAI_REALTIME_PROVIDER`** = `'openai'`

**`GEMINI_LIVE_PROVIDER`** = `'gemini'`

**`REALTIME_PROVIDERS`** = `frozenset({OPENAI_REALTIME_PROVIDER, GEMINI_LIVE_PROVIDER})`

**`MICRO_USD_PER_USD`** = `1000000`

**`TOKENS_PER_MILLION`** = `1000000`

**`OUTCOME_SUCCESS`** = `'success'`

**`OUTCOME_ERROR`** = `'error'`

**`OUTCOME_CANCELLED`** = `'cancelled'`

**`ERROR_NONE`** = `'none'`

**`ERROR_CLIENT_CANCELLED`** = `'client_cancelled'`

**`ERROR_INTERRUPTED`** = `'interrupted'`

**`ERROR_INCOMPLETE`** = `'incomplete'`

**`ERROR_PROVIDER`** = `'provider_error'`

**`ERROR_CLIENT_DISCONNECTED`** = `'client_disconnected'`

**`_OPENAI_GPT_REALTIME_2`** = `RealtimeRates(rate_card_id='openai.gpt-realtime-2.modality.2026-09-01', input_text=4000000, cached_text=400000, input_au`

**`_GEMINI_31_FLASH_LIVE`** = `RealtimeRates(rate_card_id='gemini.gemini-3.1-flash-live-preview.modality.2026-09-01', input_text=750000, cached_text=75`

**`_GEMINI_25_NATIVE_AUDIO`** = `RealtimeRates(rate_card_id='gemini.gemini-2.5-flash-native-audio-preview-12-2025.modality.2026-09-01', input_text=500000`

**`REALTIME_COST_BASIS`** = `'realtime_modality_rates_cached_subset_discounted'`

**`_OPENAI_PARSE_MARKERS`** = `(b'response.done', b'response.created')`

**`_GEMINI_PARSE_MARKERS`** = `(b'turnComplete', b'usageMetadata', b'interrupted')`

**`_GEMINI_ACTIVITY_MARKERS`** = `(b'"modelTurn"', b'"toolCall"')`

**`_GEMINI_INTERRUPTION_MARKER`** = `b'"toolCallCancellation"'`

**`_SETUP_MARKERS`** = `(b'"setup"', b'"session"')`

**`_MAX_PARSED_FRAME_BYTES`** = `8 * 1024 * 1024`

**`_MAX_MODEL_CHARS`** = `128`

**`_MAX_OPEN_RESPONSES`** = `1024`

**`MAX_RESPONSES_PER_SESSION`** = `_MAX_OPEN_RESPONSES - 1`

**`_MAX_RESPONSE_ID_CHARS`** = `256`

**`_MAX_COMPLETED_IDS`** = `1024`

**`_MAX_FLUSH_ROWS`** = `16`

**`_COUNT_FIELDS`** = `('input_text_tokens', 'input_audio_tokens', 'input_image_tokens', 'cached_text_tokens', 'cached_audio_tokens', 'cached_i`


## class `RealtimeRates`

Micro-USD per 1M tokens for one realtime model, by modality.

``cached_*`` is the rate for the cached subset of that modality's input.
Where a provider publishes no cached rate the full rate is repeated, so a
cached token is never priced below what the provider documents. Reasoning
(thinking) output bills at the text output rate.

Decorators: `dataclass(frozen=True)`

- **`rate_card_id`** = `str`
- **`input_text`** = `int`
- **`cached_text`** = `int`
- **`input_audio`** = `int`
- **`cached_audio`** = `int`
- **`input_image`** = `int`
- **`cached_image`** = `int`
- **`output_text`** = `int`
- **`output_audio`** = `int`

## class `RealtimeTurnUsage`

One provider response: modality-split counts, what the provider vouched for, and its outcome.

``cached_*`` counts are subsets of the matching ``input_*`` counts.
``modality_split_reported`` is true only when the provider itself split
input and output by modality; ``cached_split_reported`` when it split the
cached subset too, or there was nothing to split (no cached tokens, or a
single input modality). Pricing requires both.

Decorators: `dataclass(frozen=True)`

- **`provider`** = `str`
- **`outcome`** = `str`
- **`error_class`** = `str`
- **`input_text_tokens`** = `int`
- **`input_audio_tokens`** = `int`
- **`input_image_tokens`** = `int`
- **`cached_text_tokens`** = `int`
- **`cached_audio_tokens`** = `int`
- **`cached_image_tokens`** = `int`
- **`output_text_tokens`** = `int`
- **`output_audio_tokens`** = `int`
- **`reasoning_tokens`** = `int`
- **`tool_use_prompt_tokens`** = `int`
- **`usage_reported`** = `bool`
- **`modality_split_reported`** = `bool`
- **`cached_split_reported`** = `bool`
- **`provider_response_id`** = `str | None`
- **`ordinal`** = `int`

### `input_tokens(self) -> int`

`@property`

### `input_cached_tokens(self) -> int`

`@property`

### `output_tokens(self) -> int`

`@property`

### `total_tokens(self) -> int`

`@property`

### `has_tokens(self) -> bool`

`@property`

### `priceable(self) -> bool`

`@property`

Whether the provider reported enough structure to price this honestly.

## class `RealtimeRelayObserver`

Recognise provider responses in the frames a relay forwards, without retaining them.

Feed every client→upstream frame to :meth:`observe_client_frame` (it learns
the model from the session setup) and every upstream→client frame to
:meth:`observe_upstream_frame`, which returns the responses that became
final on that frame (usually none, sometimes one, occasionally two). Call
:meth:`flush` once when the relay ends: it returns the held completed turn
and every response still in flight, the latter as cancelled.

Audio frames dominate a session; they are matched by substring only and
never parsed. No frame content is stored beyond token counts and response
ids. Every method is total: bad input yields nothing.

### `__init__(self, provider: str, *, model: str | None = None) -> None`

### `observe_client_frame(self, frame: object) -> None`

### `observe_upstream_frame(self, frame: object) -> tuple[RealtimeTurnUsage, ...]`

### `flush(self) -> tuple[RealtimeTurnUsage, ...]`

Everything outstanding when the relay ends: held completed turns as they are, in-flight ones as cancelled.

**Internal methods**

### `_emit(self, turn: RealtimeTurnUsage) -> RealtimeTurnUsage`

### `_observe_openai(self, raw: bytes) -> tuple[RealtimeTurnUsage, ...]`

### `_anonymous_key(self) -> str`

### `_observe_gemini(self, raw: bytes) -> tuple[RealtimeTurnUsage, ...]`

### `_mark_gemini_in_flight(self) -> None`

### `_take_completed(self) -> RealtimeTurnUsage | None`

### `_take_completed_unchecked(self) -> RealtimeTurnUsage`

## class `_GeminiModalitySplit` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`text`** = `int`
- **`audio`** = `int`
- **`image`** = `int`
- **`present`** = `bool`
- **`populated`** = `bool`
- **`valid`** = `bool`

## Functions

### `canonical_realtime_model(model: str | None) -> str`

``models/gemini-x`` and ``gemini-x`` are the same model.

### `realtime_rates_for(provider: str, model: str | None) -> RealtimeRates | None`

### `split_cached_across_modalities(cached_total: int, *, text: int, audio: int, image: int = 0) -> tuple[int, int, int]`

Attribute an unsplit cached total to modalities, text first, never past each count.

Used by the client-reported hub path, which carries only a cached grand
total. Text first because that is the modality a stable prefix
(instructions, tools) lives in.

### `realtime_turn_cost_micro_usd(turn: RealtimeTurnUsage, rates: RealtimeRates) -> int`

Price one response on a rate table, half-up in micro-USD.

Cached subsets bill at the cached rate, the remainder of each modality at
full; reasoning bills as text output.

### `realtime_turn_cost_usd(turn: RealtimeTurnUsage, rates: RealtimeRates) -> float`

USD form of :func:`realtime_turn_cost_micro_usd` for the ``llm_usage`` telemetry path.

### `client_reported_turn(provider: str, *, input_text_tokens: int, input_audio_tokens: int, input_cached_tokens: int, output_text_tokens: int, output_audio_tokens: int) -> RealtimeTurnUsage`

Normalise the shape ``/v2/realtime/usage`` receives from the desktop client.

The client already split modalities but reports one cached grand total; it
is attributed text-first. This is telemetry for ``llm_usage`` and keeps its
historical heuristic; the relay's wire-observed rows do not use it.

### `client_reported_cost_usd(provider: str, model: str | None, turn: RealtimeTurnUsage) -> float`

Cost for the client-reported hub path.

That path predates model-keyed tables and must keep producing a number for
the ``llm_usage`` telemetry it feeds, so an unrecognised model prices on the
provider's default realtime model; an unknown provider prices as Gemini,
exactly as the endpoint always did.

### `price_realtime_turn(turn: RealtimeTurnUsage, model: str | None) -> PricedUsage | None`

The ledger cost for an observed turn, or ``None`` when it cannot be priced honestly.

### `realtime_turn_metadata(turn: RealtimeTurnUsage) -> ProviderResponseMetadata`

Normalise a turn into the gateway's provider-neutral usage shape.

## Internal functions

### `_bounded_response_id(value: object) -> str | None`

### `_public_response_id(key: str) -> str | None`

Only real provider ids reach the ledger; anonymous tracking keys do not.

### `_openai_outcome(response: Mapping[str, Any]) -> tuple[str, str]`

### `_openai_counts(usage: Mapping[str, Any]) -> dict[str, Any]`

### `_gemini_turn(usage: Mapping[str, Any]) -> RealtimeTurnUsage`

### `_gemini_delta(cumulative: RealtimeTurnUsage, baseline: RealtimeTurnUsage | None) -> RealtimeTurnUsage`

Field-wise ``cumulative - baseline``; a field that went down is a reset and counts absolute.

### `_gemini_add(pending: RealtimeTurnUsage | None, delta: RealtimeTurnUsage) -> RealtimeTurnUsage`

Accumulate a delta into the turn in progress; the split is vouched for only if every block was.

### `_gemini_modalities(details: object) -> _GeminiModalitySplit`

Split details while retaining whether every positive modality was recognized.

### `_single_modality(*counts: int) -> bool`

### `_as_bytes(frame: object) -> bytes | None`

### `_parse_json_object(raw: bytes) -> Mapping[str, Any] | None`

### `_mapping(value: object) -> Mapping[str, Any]`

### `_count(mapping: Mapping[str, Any], key: str) -> int`
