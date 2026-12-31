# `utils.sync.word_timing`

<small>`utils/sync/word_timing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/word_timing.py)</small>

Word offsets shared by sync transcription and its VAD file clock.

## Functions

### `first_word_offset(words: list[Any]) -> float`

Seconds from the start of a VAD file to its first word.

postprocess_words starts the transcript clock at this word, while the file's
timestamp, stored audio and capture evidence start where VAD did. A word
without a start time keeps the file clock.

### `shift_to_vad_file_clock(segments: list[TranscriptSegment], offset: float) -> None`

Put lines timed from the first word back on the VAD file clock.

started_at, the stored audio chunk and capture evidence share that clock. The
file can open on a cough or noise well before the first word.
