# `database.batch_pipeline_terminal_empty`

<small>`database/batch_pipeline_terminal_empty.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_terminal_empty.py)</small>

Non-paid terminal disposition CAS; immutable paid intents are never reset.

**`CANARY_OPERATION`** = `'david-held-gpu-redrive-20261017-v1'`

**`EMPTY_FAILURE`** = `{'stage': 'response_validation', 'reason': 'empty_asr'}`


## class `TerminalEmptyStore`

### `__init__(self, store, *, server_flags)`

Operator-only. `server_flags` is the serving role's live settings for an
unpinned unit, or None to refuse it; never this process's environment.

### `checked(self, tx, sid)`

### `prepare(self, sid, uid, plan, snapshot, outcome, historical_attestation, now)`

### `complete(self, sid, token, plan, uri, now, *, measured_held_vad_speech_seconds = None)`

## Functions

### `spent_canary(job)`

### `exhausted(job, historical_attestation = False)`

Only a definite empty response, never a timeout/provider/unknown failure.

### `intent_snapshot(job)`

### `idle(job, existing, now)`
