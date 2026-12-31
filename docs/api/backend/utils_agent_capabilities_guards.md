# `utils.agent_capabilities.guards`

<small>`utils/agent_capabilities/guards.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/guards.py)</small>

Deterministic quality policy shared by shadow planning and effect validation.

**`MIN_SUMMARY_TRANSCRIPT_WORDS`** = `40`

**`FEEDBACK_PER_PASS`** = `1`

**`MIN_RETIRE_TASK_DAYS`** = `7`

**`SPELLING_COLLECTIONS`** = `{'conversations', 'people', 'memories', 'memory_items'}`

**`PLACEHOLDER`** = `re.compile('\\b(?:missing|untitled|unknown|no (?:content|discernible|speech|transcript|information)|not available|not en`

**`LANGUAGE`** = `re.compile('\\b(?:language(?:s)?|translation|translat\\w*|non english|nonenglish|bilingual|multilingual|english|vietname`

**`NON_FAILURE`** = `re.compile('\\b(?:(?:is|are|was|were|remains?|appears?|looks?|seems?) (?:(?:fully|entirely|already|completely|perfectly|`

**`RECORD_REF`** = `re.compile('\\b[a-z_]+/[0-9a-f-]{8,}\\b|\\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\\b', re.IGNORECA`


## Functions

### `timestamp(value)`

Storage datetimes and ISO strings share UTC semantics; unknown times cannot authorize edits.

### `task_rejection(edit, row, records, *, now = None)`

### `spelling_rejection(edit)`

### `common_words()`

`@lru_cache(maxsize=1)`

### `vocabulary_rejection(term)`

### `normalized(text)`

### `tokens(text)`

### `has_summary_speech(speech, minimum)`

### `summary_field_rejection(kind, row, *, min_words = None)`

Storage eligibility shared by prompt projection and the effect backstop.

### `summary_eligibility(row)`

### `summary_rejection(edit, row, *, min_words = None, full = False)`

### `feedback_rejection(feedback, *, full = False)`

### `verbatim_quote(quote, value)`

A quote must occur inside one actual field, never across serialized field boundaries.

### `cap_feedback(feedback, *, usage_sink)`
