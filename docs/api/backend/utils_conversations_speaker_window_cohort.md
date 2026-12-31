# `utils.conversations.speaker_window_cohort`

<small>`utils/conversations/speaker_window_cohort.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/speaker_window_cohort.py)</small>

Who gets per-window speaker evidence: a manifest dispute abstains windows, not the recording.

Batch-authoritative conversations always qualify, so this follows the batch ramp
with no separate step. Beta apps qualify through the episodes client marker, which
only means TestFlight while episodes admit the beta channel alone. The wider
SPEAKER_EVIDENCE_MODE cohort also qualifies. Reads fail closed.

**`SPEAKER_PER_WINDOW_ENV`** = `'SPEAKER_PER_WINDOW_ENABLED'`

**`_BETA_ONLY`** = `frozenset({'beta'})`


## Functions

### `per_window_evidence(uid, segments) -> bool`
