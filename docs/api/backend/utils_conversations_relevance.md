# `utils.conversations.relevance`

<small>`utils/conversations/relevance.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/relevance.py)</small>

The one relevance decision every processed conversation passes through.

Callers say *why* they are processing (a ``ProcessingTrigger``); its row in
``processing_trigger.PROCESSING_MODES`` says whether relevance is assessed. Assessment
runs cheap deterministic rules first and asks the model only about the
ambiguous middle. Every outcome is a ``RelevanceDecision`` that is stored on
the conversation and counted, so a path that silently skips the gate shows up
as data instead of as junk in a user's list.

Discard is always recoverable (Show discarded, restore). A user's restore is
recorded as ``sync_relevance_user_kept`` and outranks every later assessment.

The ``CONVERSATION_RELEVANCE_JEV_PERCENT`` cohort asks the Jev decision model
(``relevance_jev.py``) before ``conv_discard`` for transcript-only conversations.
It discards above the default ``JEV_DISCARD_THRESHOLD`` (#14835),
unless the bounded cutoff or inclusive comparison is explicitly configured.

**`RELEVANCE_DECISION_FIELD`** = `'relevance_decision'`

**`JEV_DISCARD_THRESHOLD`** = `0.8`

**`JEV_DISCARD_THRESHOLD_ENV`** = `'CONVERSATION_RELEVANCE_JEV_DISCARD_THRESHOLD'`

**`JEV_DISCARD_INCLUSIVE_ENV`** = `'CONVERSATION_RELEVANCE_JEV_DISCARD_INCLUSIVE'`

**`_CONTENT_FREE_RULES`** = `frozenset({'filler_only', 'mic_check', 'no_content_words'})`


## class `Neighbor`

A kept conversation within the boundary gap of the one being judged.

Decorators: `dataclass(frozen=True)`

- **`conversation_id`** = `str`
- **`gap_seconds`** = `float`
- **`position`** = `Literal['before', 'after']`

## class `RelevanceDecision`

Decorators: `dataclass(frozen=True)`

- **`verdict`** = `Literal['keep', 'discard']`
- **`decided_by`** = `DecidedBy`
- **`reason`** = `str`
- **`trigger`** = `ProcessingTrigger`
- **`neighbor_id`** = `Optional[str]`
- **`jev_p_discard`** = `Optional[float]`
- **`arm`** = `Optional[RelevanceArm]`
- **`jev_threshold`** = `Optional[float]`
- **`jev_comparison`** = `Optional[Literal['>', '>=']]`

### `discard(self) -> bool`

`@property`

### `as_record(self) -> dict[str, Any]`

## class `DecisionArm`

Provider-neutral arm: probe without IO, then decide or decline (None).

Decorators: `dataclass(frozen=True)`

- **`name`** = `str`
- **`available`** = `Callable[[], bool]`
- **`decide`** = `Callable[[], Optional[RelevanceDecision]]`
- **`paid`** = `bool`

## Functions

### `find_neighbor(rows: Iterable[Mapping[str, Any]], *, conversation_id: Optional[str], started_at: Optional[datetime], finished_at: Optional[datetime], gap_seconds: float) -> Optional[Neighbor]`

The nearest visible completed conversation whose span is within ``gap_seconds``.

Pure: callers fetch candidate rows. Same boundary gap that splits
conversations, so a neighbor is exactly a conversation this one would have
joined had capture not split it.

### `content_free_rule(texts: Sequence[str], *, has_photos: bool, trusted_wake_word: bool) -> Optional[str]`

The rule id that proves ``texts`` carry no content, or None.

### `decide_relevance(*, trigger: ProcessingTrigger, texts: Sequence[str], speech_seconds: Optional[float], has_photos: bool, user_kept: bool, exempt: bool, trusted_wake_word: bool, model_discards: Optional[Callable[[Callable[[Exception], None], Optional[Neighbor]], bool]], calendar_retains: Callable[[], bool], neighbor: Callable[[], Optional[Neighbor]] = lambda: None, occasion_retains: Callable[[], Optional[str]] = lambda: None, jev_discard_probability: Optional[Callable[[], Optional[float]]] = None, arm: RelevanceArm = 'nano', record_arm: bool = False) -> RelevanceDecision`

Decide keep/discard. Thunks run only when their tier is reached.

Withheld models keep the ambiguous middle without attempting any paid arm.
Attempted paid arms run in order: Jev (when supplied),
legacy nano, deterministic tie-break. A None answer, error callback or
model exception advances the chain. The final arm uses only lexicon evidence,
never duration or raw length to discard. Photos and trusted wake words
keep when no model can assess their content. Calendar protection applies
to every discard. A capture below the short-clip floor is not sent to Jev
(its keep would stand the clip up with full notes); the quiet-minimum path
upstream normally intercepts such clips first, so a calendar rescue here
only ever keeps a short in-meeting fragment instead of discarding it.

### `final_relevance(decision: Optional[RelevanceDecision], *, discarded: bool) -> Optional[RelevanceDecision]`

The decision to store: the structuring model's empty title is its own discard.

### `sync_intake_decision(rule: str) -> dict[str, Any]`

Record for a fragment the sync intake transaction discards by rule.

Intake applies only the deterministic tier; everything else is assessed
when the sync pipeline processes the conversation (``SYNC_UPDATE``).

### `content_minimum(uid: str, conversation: Any, *, user_kept: bool = False) -> Any`

V2 pre-model content policy; owners wire this before paid relevance/notes.

Lazy import keeps the existing deterministic relevance authority import-light.
The optional minimum is a compute decision, never a duration discard verdict.

## Internal functions

### `_jev_discard_policy() -> tuple[float, bool]`

Read the bounded Jev discard cutoff and comparator at decision time.

### `_decision_chain(arms: Sequence[DecisionArm]) -> RelevanceDecision`
