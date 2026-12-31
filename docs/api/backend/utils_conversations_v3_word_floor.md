# `utils.conversations.v3.word_floor`

<small>`utils/conversations/v3/word_floor.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/word_floor.py)</small>

Count transcript words for the v3 processing and Home minimums.

**`MIN_TASK_WORDS`** = `20`

**`MIN_HOME_WORDS`** = `300`

**`_SCRIPT_LETTER`** = `regex.compile('(?V1)[\\p{L}&&[\\p{scx=Han}\\p{scx=Hiragana}\\p{scx=Katakana}\\p{scx=Hangul}\\p{scx=Thai}]]')`


## Functions

### `has_unspaced_script(text: str) -> bool`

### `text_word_count(text: str) -> int`

Count each target-script letter and each intervening whitespace word.
