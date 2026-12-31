# `utils.conversations.word_pieces`

<small>`utils/conversations/word_pieces.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/word_pieces.py)</small>

Word-sized provider pieces on writers that never reach combine_segments.

Soniox emits one segment per word and leaves joining to the live tail merge. Sync
intake sorts pieces into a transcript instead, so each stays its own stored line.

**`_MAX_GAP_SECONDS`** = `3.0`

**`_MAX_JOINED_CHARS`** = `125`

**`_SENTENCE_ENDERS`** = `('.', '?', '!')`

**`_SAME_CLOCK_SLOP_SECONDS`** = `0.01`

**`_MIN_REPEAT_WORDS`** = `5`

**`_MIN_REPEAT_SHARE`** = `0.7`

**`_REPEAT_WINDOW_SECONDS`** = `600.0`

**`_IDENTITY_FIELDS`** = `('stt_provider', 'speaker_id_scope', 'speaker_id', 'speaker', 'is_user', 'person_id', 'speaker_match_source', 'speaker_l`


## Functions

### `drop_replayed_words(existing: list[dict], incoming: list[dict], *, clock: str = 'start') -> list[dict]`

Drop retried provider pieces: a repeated ID, or a word the same stream already covers.

Text dedupe exempts one-word lines, and a joined word no longer has its own exact
range, so a redelivered batch would otherwise append the same words again. Lines with
no provider stream keep the recovery contract, where a receipt-only replay reappends.

### `other_provider_phrases(existing: Iterable[dict], *, clock: str = 'start') -> dict[tuple[str, ...], list]`

Three-word phrases per stored line, as (provider, start) for ``repeats_another_provider``.

### `repeats_another_provider(text: Optional[str], provider: str, start: float, phrases: Mapping) -> bool`

Whether most of this text is speech another provider already wrote near this moment.

Compared by words because the late provider's clock can sit minutes away from the
stored line. A word a repeat adds beyond the stored line is lost with it, so the share is high.

### `drop_repeated_word_runs(existing: list[dict], incoming: list[dict], *, clock: str = 'start') -> list[dict]`

Drop runs of one-word pieces that repeat a line another provider already wrote.

### `join_word_pieces(segments: Iterable[dict], *, joinable_ids: Optional[Collection[str]] = None, protected_ids: Collection[str] = ()) -> list[dict]`

Join one-word pieces into the same speaker's preceding piece from the same stream.

``segments`` must be in transcript order. Another provider's interleaved line does
not end a run, since it is a separate transcription; another speaker on this stream
does. Only ``joinable_ids`` may be absorbed (all when None), so an append leaves
stored history alone. ``protected_ids`` are named by a manual receipt and stay whole.

## Internal functions

### `_tokens(text: Optional[str]) -> list[str]`

### `_is_word(segment: Mapping[str, Any]) -> bool`

### `_stream(segment: Mapping[str, Any]) -> Optional[tuple[str, str]]`

### `_absorb_word(into: dict, word: dict) -> None`
