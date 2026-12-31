# `database.dream_feedback`

<small>`database/dream_feedback.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/dream_feedback.py)</small>

Privacy gate and epoch-scoped k-anonymous developer patterns, without uid.

**`OVERLAP_WORDS`** = `8`

**`WHOLE_STRING_WORDS`** = `4`

**`SENTENCE`** = `re.compile('[.!?;:。！？；：\\n]+')`


## Functions

### `words(text)`

### `strings(value)`

### `segments(text)`

### `uncased(text)`

### `validate(report: Feedback, inputs, vocabulary, *, uid = '') -> None`

### `store(uid, report: Feedback, inputs, vocabulary, *, now = None, firestore_client = None)`

### `aggregate(rows, *, k = 20)`

### `read_patterns(*, k = 20, firestore_client = None)`

## Internal functions

### `_name_terms(inputs, vocabulary)`

Explicit vocabulary terms and adjacent capitalized runs of two or more words.
