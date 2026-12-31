# `utils.llm.notes_lengths`

<small>`utils/llm/notes_lengths.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_lengths.py)</small>

One length policy shared by the notes packet, prompt and output contract.

## Functions

### `scaled_length_range(words: int) -> tuple[int, int] | None`

### `length_guide(words: int) -> str`

Body-length target scaled to the transcript: about 1.3-1.4x the one-shot notes on long meetings.

### `length_floor(words: int) -> int`

Below this a long meeting's note is missing threads the owner wanted.

### `length_ceiling(words: int) -> int`
