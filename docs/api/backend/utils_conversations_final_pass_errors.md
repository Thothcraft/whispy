# `utils.conversations.final_pass_errors`

<small>`utils/conversations/final_pass_errors.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/final_pass_errors.py)</small>

Bounded code-owned diagnostics: never log arbitrary exception messages.

**`_BACKEND`** = `Path(__file__).resolve().parents[2]`

**`_ALIASES`** = `{'word_shape': 'projection_word_shape', 'word_clock': 'projection_word_clock', 'word_sequence': 'projection_word_sequenc`

**`REFERENCE_REASONS`** = `frozenset({'no_job', 'no_result', 'job_owner_mismatch', 'job_unit_mismatch', 'binding_owner_mismatch', 'receipt_missing'`

**`_REASONS`** = `frozenset({'audio too long', 'conversation_unavailable', 'word_shape', 'word_clock', 'word_sequence', 'unit limit', 'uni`


## Functions

### `error_details(error)`
