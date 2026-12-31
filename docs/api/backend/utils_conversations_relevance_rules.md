# `utils.conversations.relevance_rules`

<small>`utils/conversations/relevance_rules.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/relevance_rules.py)</small>

Deterministic tier of the conversation relevance decision.

The relevance step (``relevance.py``) runs these rules before any model call,
and sync intake applies them inside its transaction. A rule may return
``'discard'`` only when the transcript provably carries no content a person
could want back (fillers, acknowledgements, function words, microphone
checks). It may return ``'keep'`` only when the transcript is
unambiguously substantive. Everything else returns ``None`` and the model decides.

Design constraints, in priority order:

1. A false discard hides something the user wanted, so every discard rule is
   gated by "protective" signals: any content word, digit, number word, time
   expression, task verb, capitalised mid-sentence word (likely a name), or
   text in a script the rules cannot read. When in doubt, return ``None``.
   Standalone "yes"/"no" are answers, not filler: they go to the model.
2. Duration is never a discard reason. ``speech_seconds`` is accepted for the
   interface but deliberately unused: summed segment spans are unreliable in
   practice (pre-roll offsets, 10 s quantised sync segments, single segments
   spanning several minutes for one sentence, overlapping dual-channel
   segments), and short speech can matter ("call mom before five").
3. Bounded text rules; no external I/O; microseconds per call. The calendar
   request keep guard has one default-on runtime rollback switch.
   Several test harnesses load this module with a stubbed ``utils`` package.

Measured 2026-09-23 against 286 hand-labelled conversations from one account
(106 keep, 94 discard): 0 discards of a keep label, 44 of 94 junk settled
without a model call (the previous filler check settled 8).

**`RULES_VERSION`** = `5`

**`MIC_CHECK_MAX_TOKENS`** = `20`

**`EXPLICIT_REMINDER_RE`** = `re.compile("\\b(?:remind me|don'?t forget|do not forget|remember to|note to self|make a note|take a note|set (?:a|an) (?`

**`EXPLICIT_CALENDAR_REQUEST_KEEP_ENV`** = `'EXPLICIT_CALENDAR_REQUEST_KEEP'`

**`_CALENDAR_REQUEST_RE`** = `re.compile('(?:please[ ,\\t]+|(?:can|could|would)[ \\t]+you[ \\t]+(?:please[ \\t]+)?)?(?:put[ \\t]+\\w[^\\r\\n.!?;]{0,15`

**`_CALENDAR_REQUEST_NEGATION_RE`** = `re.compile("\\b(?:not|never|no|cannot|without|except|excluding|avoid(?:ing)?|omit(?:ting)?|instead[ \\t-]+of|rather[ \\t`

**`FUNCTION_ONLY_MAX_TOKENS`** = `25`

**`KEEP_WORD_COUNT`** = `100`

**`CJK_CHARS_PER_WORD`** = `1.5`

**`_TOKEN_RE`** = `re.compile("[^\\W_]+(?:'[^\\W_]+)*|'(?:re|s|m|ve|ll|d)\\b", re.UNICODE)`

**`_ELONGATED_FILLER_RE`** = `re.compile('^(?:m+|h+m+|m+h+m+|u+h+|u+m+|a+h+|o+h+|e+h+|h?(?:a+h+)+a*|(?:ha)+h?|(?:he)+h?)$')`

**`_SENTENCE_BREAK_RE`** = `re.compile('[.!?。！？…]+')`

**`_ASR_OUTROS`** = `frozenset({'thank you for watching', 'thanks for watching', 'terima kasih telah menonton'})`

**`FALLBACK_MAX_CONTENT_DENSITY`** = `0.0`

**`FALLBACK_MIN_FILLER_RATIO`** = `0.0`


## Functions

### `has_explicit_keep_instruction(text: str) -> bool`

Retain input for normal adjudication; never authorize an action/event.

Existing reminder matching remains unchanged when the calendar guard is off.
Call per segment for new calendar forms, without coalescing speakers/turns.

### `transcript_word_count(text: str) -> int`

The model tier's word count (``conv_discard`` and the Jev tier share it).

CJK-dominant text counts two characters as a word; otherwise whitespace tokens.

### `normalize_relevance_text(text: str) -> str`

### `repeated_asr_outros(texts: Sequence[str]) -> bool`

### `deterministic_relevance(texts: Sequence[str], speech_seconds: Optional[float]) -> Tuple[Optional[Verdict], str]`

Return ``(verdict, rule)``; ``verdict`` is None when the model must decide.

``texts`` are transcript segment texts in order; ``speech_seconds`` is accepted and ignored. ``rule`` is a stable
snake_case id used as a metric label and stored with the decision.

### `deterministic_tiebreak(texts: Sequence[str]) -> Verdict`

Total decision when paid arms cannot answer; preserve rule ordering.

Extend the measured lexicon-only rule beyond its 25-token model referral
only for backchannel-bearing runs. Unknown scripts, numbers and names
remain protected. This is deliberately not calibrated to one outage.

## Internal functions

### `_is_cjk(ch: str) -> bool`

### `_is_filler(token: str) -> bool`

### `_has_mid_sentence_capital(texts: Sequence[str]) -> bool`

True when a capitalised Latin word appears after the first word of a sentence,
or a name/month homograph of a function word appears capitalised anywhere.

Proxy for a proper noun ("call Sarah", "at Blue Bottle"). ASR output from
some providers is fully lowercased, so absence proves nothing; presence
blocks a discard. "I"-forms and "OK" are ignored.

### `_tokenise(texts: Sequence[str]) -> Tuple[List[str], List[str], List[str]]`

Returns (latin_tokens, foreign_tokens, cjk_chars) from the transcript.

### `_is_mic_check(latin: Sequence[str]) -> bool`

'testing one two three', 'can you hear me' style checks and nothing else.
