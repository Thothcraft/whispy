# `utils.conversations.final_pass_pyannote`

<small>`utils/conversations/final_pass_pyannote.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/final_pass_pyannote.py)</small>

Synchronous leaf operation called in the existing bounded shadow worker.

**`OUTCOMES`** = `Counter('omi_transcription_final_pass_total', 'Pyannote final-pass outcomes', ['outcome', 'lane'])`

**`LATENCY`** = `Histogram('omi_transcription_final_pass_latency_seconds', 'Pyannote final-pass latency', ['lane'])`

**`AGREEMENT`** = `Histogram('omi_transcription_final_pass_agreement', 'Word-weighted speaker agreement with legacy', ['lane'])`

**`OWNER_DELTA`** = `Histogram('omi_transcription_final_pass_owner_delta_ratio', 'Absolute word-time owner share change versus current resolv`


## Functions

### `run_final_pass(pcm, words, resolution, cache, *, deadline, conversation_id, segments = (), vectors = None, owner_reserved = False, lane = 'legacy', include_assignments = False, diarizer_backend = None, record_outcome = True)`
