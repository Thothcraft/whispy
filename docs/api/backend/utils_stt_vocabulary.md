# `utils.stt.vocabulary`

<small>`utils/stt/vocabulary.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/vocabulary.py)</small>

Bounded per-user Soniox spelling vocabulary, independent of language hints.

Only terms are sent (never memory sentences). Source reads run off the event
loop. Cache entries expire in ten minutes and the process keeps at most 128.
Provider contract: https://soniox.com/docs/stt/concepts/context

**`FLAG_ENV`** = `'STT_VOCAB_MODE'`

**`FLAG`** = `FLAG_ENV`

**`STT_VOCAB_SHADOW_PERCENT_ENV`** = `'STT_VOCAB_MODE_SHADOW_PERCENT'`

**`MAX_TERMS`** = `100`

**`MAX_CHARS`** = `2000`

**`MAX_USERS`** = `128`

**`TTL`** = `600`

**`_STOP`** = `frozenset('The This That They Their Then There When Where What Which While After Before During User Owner Someone One An`

**`_PROPER`** = `re.compile('\\b(?:[A-Z][\\w]*(?:[ -][A-Z][\\w]*){0,2}|[a-z][a-z0-9]*\\d[a-z0-9]*)\\b')`


## Functions

### `bounded_terms(values)`

### `build_terms(people, memories, apps, vocabulary = ())`

### `cached_terms(uid)`

### `async apply_context(config, uid = None)`

## Internal functions

### `_sources(uid)`

### `async _load_terms(uid)`
