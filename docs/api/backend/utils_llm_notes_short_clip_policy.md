# `utils.llm.notes_short_clip_policy`

<small>`utils/llm/notes_short_clip_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_short_clip_policy.py)</small>

Conservative admission for the server's short-recording compute policy.

## Functions

### `has_existing_notes(conversation: Any) -> bool`

A minimum must never replace an enriched row, including a title-only one.

### `english_word_floor(conversation: Any, text: str) -> bool`

Only known English capture speech has a covered reminder/word contract.

Output-language preferences do not identify the spoken language. Unknown,
multilingual and other captures use duration only. Non-ASCII letters also
veto this rule, protecting mixed/mistagged unspaced scripts (including all
CJK extensions) without guessing their word boundaries.

### `selected_summary_app(uid: str, requested: bool, lookup: Callable[[str], Any]) -> bool`

User summary selection outranks compute thinning; an unreadable choice does too.

## Internal functions

### `_field(row: Any, name: str) -> Any`
