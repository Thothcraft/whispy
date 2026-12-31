# `utils.batch_pipeline.recovery_disposition`

<small>`utils/batch_pipeline/recovery_disposition.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/recovery_disposition.py)</small>

Content-free recovery failures and strict, in-memory silence evidence.

**`STAGES`** = `reason_values(RecoveryFailureStage)`

**`REASONS`** = `reason_values(RecoveryFailureReason)`

**`AUDIO_DURATION_TOLERANCE_SECONDS`** = `0.1`

**`EMPTY_EVIDENCE`** = `{'gpu_padded_retry': 'empty', 'multilingual_recovery': 'empty'}`

**`TWO_PROVIDER_EMPTY_EVIDENCE`** = `{'gpu_padded_retry': 'skipped_long_speech', 'multilingual_recovery': 'empty', 'second_multilingual_recovery': 'empty'}`

**`SECOND_CHANCE_EMPTY_EVIDENCE`** = `{'multilingual_recovery': 'empty', 'second_multilingual_recovery': 'empty'}`

**`LANGUAGE_GUARD_EMPTY_EVIDENCE`** = `{'gpu_language_guard': 'unsupported_language', 'multilingual_recovery': 'empty', 'second_multilingual_recovery': 'empty'`


## class `RecoveryFailure(ValueError)`

### `__init__(self, stage: str, reason: str)`

## class `MultilingualEmpty(RecoveryFailure)`

Affirmative positive VAD and a validated empty multilingual response, no content.

### `__init__(self, duration, spans, worker_speech = None)`

## class `RecoveryProviderFailed(RecoveryFailure)`

Provider failure with validated audio/VAD context for guarded failover.

### `__init__(self, duration, spans, worker_speech = None)`

## class `WordsWithoutVad(RecoveryFailure)`

Recognized words contradict zero VAD; retain both facts instead of silence.

### `__init__(self, word_count)`

## Functions

### `log_result_held(route, stage, *, exception_type = 'none', reason = 'exception')`

Content-free diagnostics; logging must not chain a private exception.

### `stage_failure(stage: str, reason: str, error: Exception) -> RecoveryFailure`

Build the same bounded failure even when diagnostic logging fails.

### `at_stage(stage: str, reason: str, operation: Callable[[], Any])`

### `inspect_audio(item, audio, *, vad = None)`

Return canonical PCM and validated strict VAD; failures never mean silence.

### `silence_payload(duration)`

### `result_outcome(payload)`

Silence requires strict-VAD evidence, including any independent subframe verdict.

### `validate_independent_silence(payload)`

### `result_vad_evidence(payload)`

Measurement from a validated result, including deterministic saved-result replay.

### `independent_silence_payload(duration, spans)`

### `padded_empty(job)`

### `padded_skipped(job)`

### `padded_long_speech(job)`

### `terminal_empty_payload(duration, spans, evidence = EMPTY_EVIDENCE, *, recognizer_receipts = None)`
