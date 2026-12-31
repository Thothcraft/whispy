# `utils.translation_core.quality`

<small>`utils/translation_core/quality.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/translation_core/quality.py)</small>

Conservative, provider-independent checks for same-language rewrites.

This is an edit heuristic, not a semantic equivalence or language oracle. In
particular, foreign edits in a mostly target-language sentence must survive.

**`NEAR_COPY_DICE`** = `0.8`

**`_ENGLISH_EDITS`** = `frozenset({'a', 'an', 'the', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'do', 'does', 'did', 'not', 'it', 'that'`


## Functions

### `lexical_overlap(source: str, output: str) -> float`

### `output_rejection_reason(source: str, output: str, target: str) -> str | None`

Reject only supported no-op/rewrite classes; never trust provider language.

## Internal functions

### `_tokens(text: str) -> list[str]`
