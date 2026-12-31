# `utils.batch_pipeline.language_receipt`

<small>`utils/batch_pipeline/language_receipt.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/language_receipt.py)</small>

Content-free language/script observations; never recognizer routing authority.

**`SUPPORTED`** = `PARAKEET_SUPPORTED_LANGUAGES_BY_MODEL['nvidia/parakeet-tdt-0.6b-v3'] - {'multi'}`

**`SCRIPTS`** = `frozenset({'latin', 'cyrillic', 'greek', 'other'})`

**`ROUTES`** = `frozenset({'parakeet', 'modulate', 'soniox', 'live_record', 'multilingual_recovery', 'none', 'other'})`

**`EVIDENCE`** = `frozenset({'audio_lid', 'declared', 'unavailable'})`

**`FIELDS`** = `frozenset({'version', 'language', 'route', 'word_count', 'letters', 'incompatible_letters', 'scripts'})`

**`ADMISSION_FIELDS`** = `frozenset({'version', 'language', 'evidence'})`


## Functions

### `bounded_language(value)`

### `expected_script(language)`

### `script_counts(words)`

### `observation(language, route, words)`

### `admission(context)`

### `auto_language_cohort(*, server_batch_only, client_platform, native_record, language)`

### `validate_admission(value)`

### `validate(value)`
