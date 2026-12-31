# `utils.batch_pipeline.empty_transcription`

<small>`utils/batch_pipeline/empty_transcription.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/empty_transcription.py)</small>

Positive STT-empty receipts, fenced to the closed audio and pending generation.

**`FIELD`** = `'record_transcription_empty'`

**`EMPTY_OUTCOMES`** = `frozenset({'silence', 'no_recoverable_speech'})`


## Functions

### `pending_generation(row)`

### `stamp(current, result, span)`

Only the validated empty-result assignment supplies terminal_empty_outcome.

Persist with the existing transcript/receipt transaction; no extra reads,
job transitions, audio changes or provider calls. Old projectors increment
the revision without refreshing this receipt, which safely invalidates it.

### `terminal(row)`

A partial empty unit, summary failure or old revision never settles STT.
