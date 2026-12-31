# `utils.stt.diarization_eval`

<small>`utils/stt/diarization_eval.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/diarization_eval.py)</small>

Text-free per-word scoring. Truth is a list of {start, end, speaker}.

**`IGNORED`** = `{None, '', 'unsure', 'noise', 'mixed', '__unsure__', '__noise__', '__mixed__'}`


## Functions

### `score_words(truth, predicted) -> dict[str, Any]`

### `score_turns(truth, turns)`

### `model_reference_wer(reference, hypothesis)`

Model disagreement diagnostic, never human-reference WER or identity truth.

### `persisted_word_turns(truth, turns)`

Choose persisted turns by overlap, including legacy overlapping groups.

A transcript group can span another group's clock even when the underlying
diarizer was exclusive. Preserve those actual groups and their identities;
never repair output or fit channels to the reference labels for scoring.
Ties use midpoint containment and then the earliest start/end/input index.

### `score_recording(truth, turns, identity_table, *, crop_start = 0.0, excluded_spans = (), model_reference = None)`

Score fixed reference word clocks against actual persisted, exclusive turns.

Truth rows: {start, end, speaker, text?}. Turn rows: {start, end,
speaker, speaker_scope?, is_user?, person_id?, text?}. Truth clocks and
excluded spans are recording-relative; turns are crop-relative and shifted
by crop_start. Identity table maps truth labels to explicit {is_user: True}
or {person_id: ...} declarations, made independently before scoring.
Returns aggregates only. Never emit labels, names, transcript or identifiers.

### `aggregate_scorecards(results)`

Pool counts, requiring the speaker-count constraint on every recording.

## Internal functions

### `_ratio(numerator, denominator)`

### `_identity(row)`

Only explicit persisted identity claims count; a channel/name is never an identity.

### `_voice(turn)`

### `_tokens(text)`

### `_alignment(reference, hypothesis)`

Deterministic Levenshtein alignment; substitutions, deletions, insertions.
