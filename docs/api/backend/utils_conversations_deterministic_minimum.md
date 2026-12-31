# `utils.conversations.deterministic_minimum`

<small>`utils/conversations/deterministic_minimum.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/deterministic_minimum.py)</small>

The §1.7 deterministic minimum — the exact no-LLM state a free conversation lands in.

Spec: `omi-knowledge-base/projects/local-models-free-tier/implementation/`
`10-backend-plumbing.md` §1.7. Referenced by W1/W2/W3/W4 and by the desktop
client's own copy (`desktop/macos/Desktop/Sources/LocalInference/`
`DeterministicConversationMinimum.swift`, S9) — keep the two algorithms in step.

Everything here is pure: same input, same output, and the only clock read is
``started_at``. Nothing in this module may import a model client, and the
guardrail test asserts that. This is what makes the minimum usable as the
deny-fallback for ``authorize_managed_compute``: it cannot itself spend.

**`TITLE_MAX_CHARS`** = `60`

**`MINIMUM_CATEGORY`** = `CategoryEnum.other`

**`DEFAULT_SOURCE_LABEL`** = `'Recording'`

**`_SENTENCE_TERMINATORS`** = `frozenset('.!?')`


## Functions

### `transcript_text(conversation: Any) -> str`

Flatten a conversation's transcript segments into one space-joined string.

Segment order is the transcript's own order. Blank segments are dropped so a
leading empty segment cannot swallow the title.

### `first_sentence(text: str) -> str`

The first sentence of ``text``: everything up to and including the first
``.``/``!``/``?``, or the whole string when it has no terminator.

### `truncate_on_word_boundary(text: str, max_chars: int = TITLE_MAX_CHARS) -> str`

Cut ``text`` to at most ``max_chars``, never mid-word when a boundary exists.

### `fallback_title(started_at: Optional[datetime], *, source_label: str = DEFAULT_SOURCE_LABEL, tz_name: Optional[str] = None) -> str`

``"Recording · 3:14 PM"`` — the empty-transcript title.

``started_at`` is the only clock. A naive datetime is read as UTC.
``tz_name`` is the user's IANA zone when the caller has one; without it the
time is rendered in UTC, which is wrong for the user's wall clock but never
non-deterministic. Callers that can cheaply resolve the zone should.

### `deterministic_minimum_title(conversation: Any, *, source_label: str = DEFAULT_SOURCE_LABEL, tz_name_provider: Optional[Callable[[], Optional[str]]] = None) -> str`

§1.7's title. Never empty — an empty title marks a conversation discarded.

``tz_name_provider`` is called at most once, and only when the transcript is
empty, so the common path costs no lookup.

### `build_deterministic_minimum_structured(conversation: Any, *, uid: Optional[str] = None, source_label: str = DEFAULT_SOURCE_LABEL, tz_name_provider: Optional[Callable[[], Optional[str]]] = None, historical: bool = False) -> Structured`

The whole §1.7 row: deterministic title, empty overview, category ``other``,
the category's fallback emoji, no action items, no events. Every other field
keeps its model default.

``uid`` is the owner. Stamp raw-title provenance for every known owner,
so a minimum never masquerades as historical full processing.
An unknown owner (None) gets no stamp. ``historical=True`` stamps the
historical tier's stand-in instead: no summary debt and a ready Home row,
but still a title the open-time summary replaces.

### `build_deferred_structured(conversation: Any) -> Structured`

A cheap, no-LLM placeholder Structured for a lazily-deferred conversation. The title is
the first few words of the transcript so the conversation list stays usable until the user
opens it (which triggers the real enrichment). A non-empty title is required — an empty one
marks the conversation discarded in `_get_conversation_obj`.

## Internal functions

### `_resolve_zone(tz_name: Optional[str]) -> Optional[tzinfo]`
