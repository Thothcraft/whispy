# `utils.llm.notes_short_clip`

<small>`utils/llm/notes_short_clip.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_short_clip.py)</small>

Default-on paid-notes floor. Word count is a compute policy, never a discard rule.

**`NOTES_MIN_WORDS`** = `12`

**`SHORT_CLIP_MAX_SPEECH_SECONDS`** = `4.0`


## Functions

### `speech_seconds(segments: Any) -> float | None`

Summed transcript segment spans, the same measure the relevance tier receives.

``None`` when no segment carries a usable span (the floor then answers on
words alone). Known span faults over-report (pre-roll, quantised chunks,
one segment spanning minutes), which keeps real speech above the floor.

### `below_short_clip_floor(*, words: int, speech_seconds: float | None, use_word_floor: bool = True) -> bool`

Few English words, or speech too brief to carry a conversation in any language.

### `has_explicit_reminder(segments: Any) -> bool`

### `quiet_minimum(uid: str, conversation: Any, *, tz: str | None = None, user_kept: bool = False, summary_app_selected: bool = False) -> Any`

A short nonempty speech capture is kept, without any paid notes.

Known English captures use words or speech duration; other/unknown languages
use duration alone because reminder patterns only cover English. Existing
notes and user-selected apps always bypass the floor. Eligible clips skip
the relevance tiers and notes model.

The emoji is the minimum's deterministic category emoji (💬): a blank value
does not render blank in the app, it renders the client's random fallback.
