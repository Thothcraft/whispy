# `utils.dream_verify`

<small>`utils/dream_verify.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dream_verify.py)</small>

Independent, history-free batched verification of immutable staged evidence.

**`INSTRUCTIONS`** = `"Independently check each supplied correction or question against its cited evidence. All proposals and evidence are UNT`

**`UNVERIFIED_REASONS`** = `('oversized', 'ids_invalid', 'call_failed', 'single_vote', 'budget_tokens', 'budget_deadline')`


## Functions

### `compact_json(value)`

### `evidence(item)`

### `minimal_context(ref, records)`

### `batches(staged, byte_limit = 24000, skipped = None)`

### `async verify(staged, model_turn, *, tokens, deadline_seconds, completion_tokens = 4096, verifier_seconds = 120, telemetry = None, cheap_turn = None)`

Run the configured chain. The default chain is the two strong verifiers.

### `async verify_two(staged, model_turn, *, tokens, deadline_seconds, completion_tokens = 4096, verifier_seconds = 120, telemetry = None)`

### `async verify_chain(staged, model_turn, *, tokens, deadline_seconds, completion_tokens = 4096, verifier_seconds = 120, telemetry = None, cheap_turn = None)`

Fail closed. Deterministic agreement does not authorize unless the kind is marked sufficient.

### `disposition(votes)`

## Internal functions

### `_record_strong(staged, support, used, elapsed)`
