# `utils.speakers.recurring_voices`

<small>`utils/speakers/recurring_voices.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speakers/recurring_voices.py)</small>

Pure, precision-first policy for private batch-only recurring voices.

**`MAX_PROFILES`** = `25`

**`MAX_NEW`** = `3`

**`CANDIDATE_AGE`** = `30 * 86400`

**`MIN_SECONDS`** = `30`


## Functions

### `active(profile, now)`

### `vector(profile, now, owner)`

### `retract(profile, conversations)`

### `evaluate(centroids, prints, profiles, conversation_id, now, *, owner_reserved = False, created_ids = (), evidence_at = None)`

Return new profile state, cluster identities, events and match outcomes.

Candidates compete for learning but cannot identify speech until recurrence.
All person prints and all profiles share one calibrated margin arbitration.

### `near_misses(embedding, prints)`
