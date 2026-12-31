# `utils.observability.recurring_voices`

<small>`utils/observability/recurring_voices.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/recurring_voices.py)</small>

Closed, zero-initialized recurring voice measurements; no identifiers.

**`PROFILES`** = `Counter('omi_recurring_voice_profiles_total', 'Recurring profile lifecycle', ['event'])`

**`MATCHES`** = `Counter('omi_recurring_voice_match_total', 'Recurring voice arbitration', ['outcome'])`

**`SPEECH`** = `Counter('omi_final_pass_identity_speech_seconds_total', 'Final pass word-time identity mix', ['identity'])`


## Functions

### `profile_event(event)`

### `match_outcome(outcome)`

### `identity_speech(identity, seconds)`
