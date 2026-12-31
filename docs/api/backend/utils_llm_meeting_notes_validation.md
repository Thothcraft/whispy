# `utils.llm.meeting_notes_validation`

<small>`utils/llm/meeting_notes_validation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/meeting_notes_validation.py)</small>

Non-prompt validation and sanitization for meeting-notes output.

These helpers were split out of ``conversation_processing`` so that module stays
focused on LLM orchestration. ``conversation_processing`` re-exports the names
callers and tests already import from it.

**`PRESENTATION_CONTRACT_VERSION`** = `'v3'`

**`_MARKDOWN_LINK_RE`** = `re.compile('\\[([^\\]\\n]*)\\]\\(([^)\\n]*)\\)')`

**`_PARENTHETICAL_RE`** = `'(?<!\\])\\(((?:[^()\\n]|\\([^()\\n]*\\))+)\\)'`

**`_BRACKET_UNIT_RE`** = `re.compile('\\[[^\\[\\]\\n]*\\]\\([^\\n)]*\\)|[\\[［【][^\\[\\]［］【】\\n]*[\\]］】]')`

**`_CITATION_UNIT_RE`** = `re.compile('\\[[^\\[\\]\\n]*\\]\\([^\\n)]*\\)|' + _PARENTHETICAL_RE + '|[\\[［【][^\\[\\]［］【】\\n]*[\\]］】]')`

**`_CODE_RE`** = `re.compile('(?m)^[ \\t]{0,3}(?P<fence>`{3,}|~{3,})[^\\n]*\\n[\\s\\S]*?(?:^[ \\t]{0,3}(?P=fence)[`~]*[ \\t]*(?:\\n|$)|\\Z`

**`_ID_LIKE_RE`** = `re.compile('[A-Za-z0-9][A-Za-z0-9._:-]{0,95}\\Z')`

**`_SEGMENT_UUID_RE`** = `re.compile('[0-9a-f]{8}-[0-9a-f]{4}-[45][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}', re.I)`

**`_CLUSTER_RE`** = `re.compile('[?]?[0-9A-Za-z]{1,3}\\Z')`

**`_SAFE_MARKDOWN_SCHEMES`** = `{'http', 'https', 'mailto'}`

**`_REMOVAL_MARKER`** = `'\x00'`

**`_ADORNMENTS`** = `str.maketrans('', '', '\u200b\u200c\u200d\u2060\ufeff')`

**`_SPEAKER_PLACEHOLDER_RE`** = `re.compile('(?i)\\b(?:spk|speaker)[ _]c?\\d+\\b:?[ \\t]*')`

**`TWO_NAME_LEAD_MAX_CHARACTERS`** = `70`

**`_UNSPACED_SCRIPT_RANGES`** = `'\u0e00-\u0e7f\u0e80-\u0effက-႟ក-\u17ff\u3040-ヿ㐀-䶿一-鿿가-\ud7afｦ-ﾟ'`

**`_UNSPACED_SCRIPT`** = `re.compile(f'[{_UNSPACED_SCRIPT_RANGES}]')`

**`_SPACED_WORD_CHAR`** = `f'[^\\W{_UNSPACED_SCRIPT_RANGES}]'`

**`_INFLECTED_NAME_MIN_CHARACTERS`** = `4`

**`_INFLECTION_MAX_SUFFIX_CHARACTERS`** = `4`

**`_NAME_VOWELS`** = `frozenset('aeiouyàáâãäåąæèééêëęìíîïòóôõöøùúûüýаеёиоуыэюяіїє')`

**`_APOSTROPHES`** = `str.maketrans({'’': "'"})`


## class `PresentationContractReport`

Bounded, content-free evidence about generated-note conformance.

Decorators: `dataclass`

- **`repairs`** = `set[str]`
- **`violations`** = `set[str]`

### `needs_revision(self) -> bool`

`@property`

## Functions

### `identifier_in_text(identifier: str, text: str) -> bool`

Require the complete asserted identifier, without extracting identities.

Kept local (duplicated from ``database.notes_identity``) on purpose: this
validation module is imported by isolated-environment tests that stub the
``database`` package, and the notes-identity module legitimately pulls in
Firestore-bound ``person_aliases``. The corroboration check here only needs
the pure regex, not the persistence graph.

### `validate_structured_source_segment_ids(structured: Structured, transcript_segment_ids: Optional[Iterable[object]]) -> Structured`

Drop fabricated/duplicate evidence references from any summary output.

The caller supplies IDs from typed ``TranscriptSegment`` objects. This
boundary intentionally has no transcript-string parser: external text and
bracket-like content are not evidence of a persisted segment identity.

### `repair_note_citations(text: str, valid_ids: set[str], *, safe_fallback: bool = True, uuid_parentheticals_only: bool = False, report: Optional[PresentationContractReport] = None) -> tuple[str, list[str]]`

Sweep to a fixed point: removing an inner unit may expose an outer shell.

Stored note presentation can opt into just UUID-only citation units.

### `visible_text_fields(structured: Structured) -> list[tuple[Any, str]]`

### `enforce_structured_presentation_contract(structured: Structured, transcript_segment_ids: Optional[Iterable[object]], *, safe_fallback: bool = False) -> PresentationContractReport`

Keep internal evidence identifiers out of user-visible generated notes.

Citation-only syntax is repaired deterministically and moved into the typed
evidence field. A known source ID in ordinary prose is ambiguous and asks
the caller for one revision pass. ``safe_fallback`` removes that identifier
after the revision budget is exhausted. UUID-like prose outside citation units is preserved.

### `strip_speaker_placeholders(text: str) -> str`

Drop leftover Speaker N / SPEAKER_00 tokens rather than inventing a name.

### `sanitize_structured_speaker_placeholders(structured: Structured) -> Structured`

Strip diarization placeholders from every user-visible notes field.

### `title_names_any_person(title: str, people: Iterable[str]) -> bool`

True when the title already names one of ``people`` (see ``_name_mentions``).

Title and names are NFC-normalized and ’ reads as ' before matching.

### `presentable_title_people(people: Sequence[str], transcript_segment_ids: Optional[Iterable[object]]) -> list[str]`

The title people whose names presentation would keep: no speaker placeholder, no transcript ID.

The title lead runs after presentation sanitization, so a name that sanitization
would strip must not reach the title through it.

### `lead_title_with_people(title: str, people: Sequence[str]) -> tuple[str, bool]`

Lead a title that names none of the identified people with their names (#3602).

The prompt asks the model to name the one or two most central of them; this
deterministic repair covers only the case where it names nobody. A title that
already names any of them is kept as written, however many it names: names
cannot be removed from the model's prose without rewriting it, and replacing
the title would lose its topic. ``Name: Title`` reads the same in every
response language, joins at most two people, and never invents a title or a
name.

### `attach_notes_identity_context(structured: Structured, roster: Optional[MeetingRoster], frame_count: int, background_body: str) -> None`

Carry server context to the note-save seam, outside the client/model schema.

### `validate_rich_meeting_notes(structured: Structured, *, transcript_body: str, roster: Optional[MeetingRoster], has_background_context: bool, background_body: str = '') -> Structured`

Server-side guardrails for rich-only fields; the flag-off path never runs this.

Names and emails require exact textual or attendee corroboration even when
frames are supplied to the model.
The account owner is never a participant. Insights exist only with background context,
capped at 4 entries of <=30 words. At most one side_notes section survives,
forced last with heading "Side notes" and 1-4 bullets.

## Internal functions

### `_validate_source_segment_ids(values: Any, valid_ids: set[str]) -> list[str]`

Keep valid, unique source IDs in model order; reject all other values.

### `_id_pattern(source_id: str) -> re.Pattern[str]`

### `_clean_after_removal(text: str) -> str`

### `_clean_separators(text: str) -> str`

Clean separators only inside a unit whose citation content was removed.

### `_clean_parenthetical_removals(text: str) -> str`

### `_bracket_ids(content: str, valid_ids: set[str]) -> list[str]`

### `_repair_note_citation_pass(text: str, valid_ids: set[str], *, safe_fallback: bool = True, uuid_parentheticals_only: bool = False, report: Optional[PresentationContractReport] = None) -> tuple[str, list[str]]`

Render-time sweep and generation-time gate; never edit a partial bracket unit.

Unknown single-token brackets are ambiguous in strict mode. Safe Markdown
links take precedence over that grammar, including ID-shaped ordinary labels.
Mixed brackets containing known IDs require revision, or unwrap their remaining prose in fallback.

### `_normalize_for_match(text: str) -> str`

### `_name_pattern(name: str) -> re.Pattern[str]`

### `_name_mentions(name: str) -> list[str]`

The full name, its first name, its surname (3+ characters), and any unspaced-script token.

One unspaced-script character (a common family name such as 王) or a
two-letter surname ("Li") is too common to count as a mention on its own.
A single-token mention of 4+ characters also matches inflected forms; that
over-matches some ordinary words ("Mark" in "Market", "Anna" in "Annual").
A false match only keeps a title without a lead, so the matcher must never
drive a change to a title the model wrote.
