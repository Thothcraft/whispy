# `utils.batch_pipeline.held_terminal`

<small>`utils/batch_pipeline/held_terminal.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/held_terminal.py)</small>

Pure retained-hold classification shared by merge and partial projection.

**`OPERATOR_INTENTS`** = `('speech_redrive', 'terminal_disposition', 'silence_disposition')`

**`RETAINED_DIGEST_CHANGED`** = `'retained_digest_changed'`


## Functions

### `retained_digest_changed_held(job: dict) -> bool`

The unit's input settled after a repeatable pinned-source digest disagreement.

Its source cannot be re-read into the original manifest, so automatic
maintenance must not requeue it; a reviewed operator redrive still can.

### `held_without_recovery(job: dict) -> bool`

A quarantined unit that nothing automatic will change.

Its recovery settled without words or hit the hard independent duration
limit before spending (``failed_held``), or its
recorded recovery policy is off and no paid call was ever authorized. Either
way its encrypted audio stays server-side for a reviewed operator redrive.
