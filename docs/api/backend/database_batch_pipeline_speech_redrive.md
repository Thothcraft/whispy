# `database.batch_pipeline_speech_redrive`

<small>`database/batch_pipeline_speech_redrive.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_speech_redrive.py)</small>

Explicit operator intents; a new recognizer preserves every spent paid token.

**`PAID_EPOCH`** = `2`

**`ORDINARY_EMPTY_OPERATION`** = `'ordinary-empty-independent-recovery-v2'`

**`ORDINARY_EMPTY_MAX_UNITS`** = `2`

**`ORDINARY_EMPTY_MAX_DECODED_AUDIO_SECONDS`** = `47.6`


## class `SpeechRedriveStore`

### `__init__(self, store, *, server_flags, max_attempts = 1)`

Operator-only. `server_flags` is the serving role's live settings for an
unpinned unit, or None to refuse it; never this process's environment.

### `checked(self, tx, segment_id)`

### `observe_preflight(self, segment_id, owner_id, expected_recovery, now, seconds)`

Retain acoustic custody evidence without creating a paid intent.

### `terminal(job, existing, now)`

`@staticmethod`

### `prepare(self, segment_id, owner_id, plan_digest, expected_recovery, now, *, gpu_padded_retry_empty = False, silent = False, repair = False, ordinary_empty_independent = False)`

### `start(self, segment_id, token, plan_digest, now)`

### `observe_vad(self, segment_id, token, plan_digest, seconds)`

Retain measured evidence even when a prepared call is budget-held.

### `settle(self, segment_id, token, plan_digest, now, result_uri = None, *, failure = None, outcome = 'success', measured_held_vad_speech_seconds = None, independent_silence = False)`

## Functions

### `independent_redrive(job)`

### `ordinary_empty_redrive(job)`

Explicit operator route for worker-empty units with a spent empty epoch2.

The original epoch1 and epoch2 stay immutable. A persisted Soniox route
checks its retained epoch2, so replay/reconciliation uses the same proof.
This predicate does not authorize a new cohort or bypass terminal/privacy
checks; the CLI and prepare() require those separately.

### `replaceable_modulate_intent(job, marker, *, ordinary_empty = False)`

### `repair_intent(job, marker)`

### `expected_route(job, marker)`

(paid epoch, provider) a marker must carry; the explicit repair is its own route.
