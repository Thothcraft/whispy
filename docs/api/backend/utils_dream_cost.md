# `utils.dream_cost`

<small>`utils/dream_cost.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dream_cost.py)</small>

Per-attempt Dream cost from gateway rate cards, and tokenizer-free token estimates.

Serialized UTF-8 bytes are converted at 3.5 bytes per token, rounded up. 3.5 is
denser than the roughly 4 bytes/token English average, so the estimate sits
slightly above typical Gemini counts. It is not a byte-as-token ceiling.

gemini-3.8-flash is priced from the global-endpoint card in ``rate_cards``.
A model listed under ``unpriced_models`` still reports status ``unpriced``
and never a zero dollar cost. Cache storage uses the card's
``cache_storage_micro_usd_per_million_token_hours``.

**`RATE_CARD_FILE`** = `Path(__file__).resolve().parents[1] / 'llm_gateway' / 'config' / 'cost_rate_cards.yaml'`

**`BYTES_PER_TOKEN`** = `3.5`

**`TOKENS_PER_MILLION`** = `1000000`

**`VERIFIER_CALL_FLOOR`** = `1024`

**`VERIFIER_BATCH_BYTES`** = `24000`

**`VERIFIER_FRAMING_BYTES`** = `512`

**`HOLD_HEADROOM_SHARE`** = `0.1`


## Functions

### `estimate_tokens(nbytes)`

### `unpriced_card(provider, model)`

Return the unpriced-model entry, or None when the model is not listed there.

### `price_attempt(provider, model, *, prompt_tokens, cached_tokens, completion_tokens, cache_write_tokens = 0, cache_storage_token_seconds = 0, at = None)`

Return ``(micro_usd, status)``. ``status`` is ``priced`` or ``unpriced``.

Unpriced is never coerced to zero. Cache writes without a write rate, or
storage seconds without a storage rate, make the attempt unpriced.

### `cached_input_price_ratio(provider, model, prompt_tokens)`

Return cached-input cost as a fraction of uncached input cost.

This deliberately reads the same active rate card and context tier as
``price_attempt``. ``None`` means there is no verified ratio, so callers
must count cached input at the full uncached rate.

### `price_weighted_tokens(provider, model, *, prompt_tokens, cached_tokens, completion_tokens, cache_reported = True)`

Convert usage to uncached-input-price-equivalent tokens.

Missing or unreported cache usage gets no discount. Rounding up keeps the
pass budget conservative while preserving exact rate-card ratios.

### `minute_burndown_tokens(provider, model, *, weighted_tokens, completion_tokens, prompt_tokens = 0)`

Reserved-capacity burndown for the shared minute ceiling.

``weighted_tokens`` already counts cached input at its rate-card fraction and
completion at 1; reserved burndown counts output at the output/input price
ratio (5 for gemini-3.8-flash), so the completion is topped up to that ratio.
Without a verified card the output is counted at 5, never less.

### `conservative_attempt_micro(provider, model, input_tokens, completion_tokens)`

Unknown billed usage: the whole input at the uncached rate, plus completion.

Returns ``(None, 'unpriced')`` when the model has no verified card.

### `verification_reserve_tokens(staged, *, completion_tokens)`

Token hold for verifying staged evidence: two calls per verifier batch.

Batches follow ``dream_verify.batches`` at its 24000-byte evidence ceiling;
each call is charged its batch bytes, the framed instructions and its bounded
completion, and at least the verifier's 1024-token start floor. Oversized
items are never sent, so they reserve nothing.

### `verification_hold_tokens(staged, *, completion_tokens, pass_tokens)`

Main-loop hold: the staged reserve plus headroom for what the next turn may stage.

A turn can return proposals and finish together, after the hold was computed,
so the hold also pays for one more full batch, up to a share of the pass budget
so a small pass is not starved before it stages anything.

### `charge_attempts(attempts, *, ceiling, provider, model)`

Token charge and dollar status for one gateway turn.

Complete attempts use their reported tokens. Incomplete billed attempts
take the one-attempt ceiling when that is larger than the partial report.
``attempts is None`` means the caller should fall back to aggregates.

## Internal functions

### `_load_yaml()`

### `_storage_micro(card, token_seconds)`

### `_batch_call_tokens(batch_bytes, completion_tokens)`
