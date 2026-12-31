# `utils.conversations.episode_vacuity`

<small>`utils/conversations/episode_vacuity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/episode_vacuity.py)</small>

Detect whole-field generic fallback prose, rather than phrases inside facts.

**`_FILLER`** = `re.compile('(?:a\\s+)?(?:brief exchange|quick chat|no (?:clear |concrete |meaningful )?(?:topic|topics|decisions?|conten`


## Functions

### `is_vacuous_note(note: Any) -> bool`

## Internal functions

### `_is_filler(text: str) -> bool`
