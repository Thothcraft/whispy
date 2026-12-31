# `utils.batch_pipeline.recovery_recognizers`

<small>`utils/batch_pipeline/recovery_recognizers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/recovery_recognizers.py)</small>

Validated single-call recognizers for fenced CPU batch recovery.

**`MODULATE_SAFE_UPLOAD_BYTES`** = `95 * 1024 * 1024`


## Functions

### `recognizer_attempt(operation)`

A validated word response with no VAD remains billable, never silence.

### `independent_ready()`

### `transcribe(item, binding, audio, *, multilingual = None, force_recognition = False, worker_speech = None)`

Use the sync client directly, with no whole-upload coordinator or retries.

### `second_transcribe(item, audio, empty, second_chance = False, takeover_max_seconds = None)`

One independent Soniox async call after Modulate's validated empty response.

### `independent_audio(item, audio, empty)`

### `independent_payload(response, duration, spans, worker_speech = None)`

### `async second_transcribe_async(item, audio, empty, second_chance = False)`

### `canonical_wav(pcm)`

### `recovery_audio(pcm)`

Keep small WAVs unchanged; losslessly compress large units before one POST.

Modulate accepts FLAC (https://platform.modulate.ai/pricing). Check the
encoded size too: noisy PCM may not compress enough. That refusal follows
the same guarded independent-provider path as a failed Modulate call.

### `validate_response(response, duration, spans, *, multilingual)`

### `words_payload(duration, spans, words, language, *, worker_speech = None)`
