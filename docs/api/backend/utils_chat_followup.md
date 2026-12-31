# `utils.chat_followup`

<small>`utils/chat_followup.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/chat_followup.py)</small>

Grounded closing question for a typed chat answer.

The on-device realtime voice lane already ends about two thirds of its answers
with a grounded question, and those sessions run roughly four turns. The typed
lanes end with a question 4-9% of the time, and recall answers ("what did X
say", "when did we...") never do, even though most of them have an obvious next
hop into the same source. This module is the typed lane's half of closing that
gap: the model appends one question after a delimiter on its own final line,
and the backend lifts it off the visible text into a structured
``followUp`` content block the clients render as one tappable chip.

The delimiter, not a heuristic, is what makes the tail separable. Guessing which
trailing sentence of a free-form answer was "the follow-up" would mis-fire on
answers that legitimately end in a question, and would leave the chip and the
prose saying the same thing twice.

**`FOLLOWUP_DELIMITER`** = `'<<<FOLLOWUP>>>'`

**`FOLLOWUP_BLOCK_TYPE`** = `'followUp'`

**`MAX_FOLLOWUP_WORDS`** = `18`

**`MAX_FOLLOWUP_CHARS`** = `160`

**`_GENERIC_PATTERNS`** = `[re.compile(pattern) for pattern in ('^anything else\\b', '^is there anything else\\b', '^(do you )?want (more|any more|`

**`_WHITESPACE`** = `re.compile('\\s+')`

**`_INTERNAL_TERMINATOR`** = `re.compile('[?!]|\\.\\s+["\\\'(\\[]*[A-Z0-9]')`

**`_MIN_MARKER_RESIDUE`** = `2`

**`FOLLOWUP_PROMPT_SECTION`** = `f"""\n<closing_question>\nEnd a grounded answer with exactly one follow-up question, on its own final line, after the ma`


## class `FollowUpTailStreamFilter`

Withhold the follow-up tail from the token stream the user watches.

The tail is model output like any other token, so it would otherwise stream
into the visible answer and then be removed when the terminal frame lands —
the chip's text flashing in the prose first. This filter buffers only the
trailing characters that could still turn out to be the delimiter, so normal
text is emitted with no added latency.

### `__init__(self, delimiter: str = FOLLOWUP_DELIMITER) -> None`

### `suppressing(self) -> bool`

`@property`

Whether the delimiter has been seen and the rest is being swallowed.

### `push(self, chunk: str) -> str`

Feed one streamed chunk; return the part safe to show now.

### `flush(self) -> str`

Release anything still held once the stream ends without a tail.

## Functions

### `strip_partial_followup_delimiter(text: str) -> str`

Drop a half-written delimiter left at the end of a cut-short answer.

### `split_followup_tail(text: Optional[str]) -> Tuple[str, Optional[str]]`

Split a raw model answer into its visible text and its follow-up question.

Returns ``(visible_text, question)``. ``question`` is ``None`` when the model
emitted no tail, or emitted one that cannot be shown as a chip (empty, not a
question, multi-sentence, over-long, or generic). The delimiter and anything
after it are removed from ``visible_text`` either way — a half-formed tail
must never leak into the transcript.

### `build_followup_block(message_id: str, question: str) -> Dict[str, Any]`

The wire shape both shells render as one tappable chip.

### `followup_content_blocks(message_id: str, question: Optional[str], *, visible_text: str, failed: bool) -> List[Dict[str, Any]]`

The ``content_blocks`` a finished assistant turn should carry.

Empty for every turn that must not invite a next question: a failed,
errored, or timed-out turn, an empty answer, or an answer that is itself a
clarifying question.

## Internal functions

### `_partial_delimiter_suffix_length(text: str, delimiter: str) -> int`

Length of the trailing run of ``text`` that could still become ``delimiter``.

### `_normalize_question(question: str) -> str`

### `_is_generic(question: str) -> bool`

### `_answer_is_itself_a_question(visible_text: str) -> bool`

True when the answer already ends by asking the user something.

A clarifying answer plus a chip asks two questions at once, and the chip is
the one the user did not need.
