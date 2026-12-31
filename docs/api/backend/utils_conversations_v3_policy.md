# `utils.conversations.v3.policy`

<small>`utils/conversations/v3/policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/policy.py)</small>

Pure v3 intent policy shared by projection, processing and on-open notes.

**`ROTATION_PAUSE_SECONDS`** = `1.5`

**`LIVE_SUMMARY_FIELD`** = `'v3_live_summary'`

**`ROTATION_CAP_FIELD`** = `'v3_rotation_cap_seconds'`

**`TRANSCRIPT_WAIT`** = `timedelta(minutes=15)`


## Functions

### `live_summary_target(row)`

### `field(row, name)`

### `flag(row, name)`

A v3 boolean marker is set only when it is literally True (never a truthy stand-in).

### `manual_intent(row)`

### `explicit_retry(row, trigger)`

### `full_notes(row, trigger = ProcessingTrigger.CAPTURE_END)`

### `transcription_pending(row)`

A partial-recording repair still has audio to transcribe.

The partial marker stays on the recording after its coordinator settles, so its presence alone
is not pending work. Runs number their generations from 1: nothing is planned yet at 0, and a
planned generation is outstanding until it is applied.

### `transcription_failed(row)`

### `created_eligible(row)`

A visible, completed, notes-bearing derived row owes one conversation-created delivery.

Mirrors the legacy suppressions: discarded, locked, recordings, free-tier terminal minimums
(terminal_no_derived_effects) and silent backfill never fan out; hidden rows wait for visibility.

### `builder_eligible(row)`

A source recording the builder places into stretches (live and backfill passes alike).

### `awaiting_transcript(row, now, cap_seconds)`

A recording whose transcript has not landed yet: missing transcript is not silence.

Bounded, so a stuck row cannot hold the previous stretch open: a live row that is past the
rotation cap has heard no speech (it would have sealed), and a sealed row waits TRANSCRIPT_WAIT.
