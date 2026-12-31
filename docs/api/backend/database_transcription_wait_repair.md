# `database.transcription_wait_repair`

<small>`database/transcription_wait_repair.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/transcription_wait_repair.py)</small>

One-time display-only observation for legacy queued audio missing seal clocks.

Never changes jobs, audio custody, wait generations, or first-admission metrics.
The caller enumerates a bounded owner scope; this CAS rechecks every sampled
job and only writes the separate observation when the original seal stamp and
an earlier observation are both absent.

**`OBSERVED_FIELD`** = `'home_transcription_queue_observed_at'`

**`ROW_FIELDS`** = `[OBSERVED_FIELD, 'record_admitted_at', 'status', 'record_lane_owner', 'home_transcription_deadline_at', 'episode_transcr`

**`JOB_FIELDS`** = `['owner_id', 'conversation_id', 'state', 'audio_uri']`


## Functions

### `observe_legacy_queue(client, uid, cid, job_refs, now, *, apply = False)`
