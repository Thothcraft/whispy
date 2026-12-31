# `database.batch_ramp`

<small>`database/batch_ramp.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_ramp.py)</small>

Bounded, metadata-only owner-load reads at new admission boundaries.

**`EXCLUDED`** = `Counter('omi_batch_ramp_heavy_owner_excluded_total', 'New partial-ramp admission decisions routed to legacy by owner loa`

**`EXCLUSION_MEMO_SECONDS`** = `60`

**`EXCLUSION_MEMO_LIMIT`** = `1024`


## Functions

### `read_owner_load(uid, *, firestore_client = None, now = None, incoming_audio_seconds = 0, stage = None)`

Read fresh load or decline certification for a recently excluded owner.

A memo hit returns no numeric snapshot, so it cannot report stale, smaller
backlog or certify a light owner. Drained owners may stay on legacy for at
most 60 seconds. Scope by client and stage as well as uid; never retain
content, durations or load counts in the bounded process-local memo.

### `ramp_admission_policy(uid, policy, *, incoming_audio_seconds = 0, firestore_client = None, content_id = None, conversation_id = None, evidence: IntakeRouteEvidence | None = None)`

Filter only a new admission. Callers must honour prior durable owners first.

Outside a partial ramp or with the kill switch off this does no reads.
Read failures keep new work on the existing legacy path. They cannot cancel
or reroute previously accepted batch work. ``evidence`` records only this
request's owner-load exclusion for the caller's intake outcome counter; the
durable-owner returns above are prior decisions, not fresh exclusions.
