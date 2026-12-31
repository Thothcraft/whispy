# `utils.llm.notes_language_inputs`

<small>`utils/llm/notes_language_inputs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_language_inputs.py)</small>

Read an existing STT classification; never infer language from short/noisy text.

## Functions

### `in_profile_segments(segments: Sequence[Any]) -> list[Any]`

Keep undetermined speech; suppress only an explicit out_of_profile decision.
