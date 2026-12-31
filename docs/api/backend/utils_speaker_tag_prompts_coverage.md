# `utils.speaker_tag_prompts.coverage`

<small>`utils/speaker_tag_prompts/coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_tag_prompts/coverage.py)</small>

Cheap, conservative stored-audio bounds for prompt clips.

Legacy file durations are estimates, not proof of speech or continuous audio.
They only reject windows clearly outside the listed chunks; transcription is
still required before a prompt can be offered.

## Functions

### `prompt_window_covered(conversation: Mapping[str, Any], start: float, end: float) -> bool`

Require v2 span coverage or legacy file bounds for the complete window.

## Internal functions

### `_seconds(value: Any) -> float | None`
