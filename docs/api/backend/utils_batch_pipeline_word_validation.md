# `utils.batch_pipeline.word_validation`

<small>`utils/batch_pipeline/word_validation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/word_validation.py)</small>

Pure batch word-clock validation shared by GPU workers and CPU projections.

## class `ValidationReason(Enum)`

- **`UNSUPPORTED_LANGUAGE`** = `'unsupported_language'`
- **`WORD_SHAPE`** = `'word_shape'`
- **`WORD_CLOCK`** = `'word_clock'`
- **`WORD_SEQUENCE`** = `'word_sequence'`
- **`VAD_NONFINITE`** = `'vad_nonfinite'`
- **`VAD_ORDER`** = `'vad_order'`
- **`VAD_BOUNDS`** = `'vad_bounds'`
- **`EMPTY_ASR`** = `'empty_asr'`
- **`NO_OWNED_WORDS`** = `'no_owned_words'`

## class `BatchValidationError(ValueError)`

A closed reason code, never a provider exception message.

### `__init__(self, reason: object)`

## Functions

### `validate_words(words, duration)`
