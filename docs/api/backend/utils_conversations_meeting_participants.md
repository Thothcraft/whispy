# `utils.conversations.meeting_participants`

<small>`utils/conversations/meeting_participants.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/meeting_participants.py)</small>

Normalize meeting participants into a factual roster.

Pure helpers: no I/O and no imports outside ``models/``. The roster feeds the
shared prompt prefix and the notes post-validator, so every claim in it must
come from meeting metadata or the user's people catalog — never inferred from
the transcript itself.

**`_AI_AGENT_NAMES`** = `frozenset({'boardy', 'otter', 'otter.ai', 'fireflies', 'fred from fireflies', 'read.ai', 'fathom', 'tl;dv', 'notetaker',`

**`_AI_AGENT_FIRST_TOKENS`** = `frozenset({'boardy', 'fireflies', 'otter.ai', 'read.ai', 'tl;dv'})`

**`_AI_AGENT_PHRASES`** = `('omi agent', 'zoom ai companion', 'fred from fireflies', 'notetaker')`

**`_AI_DOMAINS`** = `frozenset({'otter.ai', 'fireflies.ai', 'boardy.ai', 'read.ai', 'fathom.video', 'tldv.io'})`

**`_FREEMAIL_DOMAINS`** = `{'gmail.com', 'googlemail.com', 'yahoo.com', 'hotmail.com', 'outlook.com', 'live.com', 'msn.com', 'icloud.com', 'me.com'`

**`_BIDI_MARKS`** = `re.compile('[\u200e\u200f\u202a-\u202e\u2066-\u2069]')`

**`_UNREAD_PREFIX`** = `re.compile('^\\s*\\(?\\d{1,4}\\)?\\s+')`

**`_UNREAD_SUFFIX`** = `re.compile('\\s*[-–—|]\\s*\\(\\d{1,6}\\)\\s*$')`

**`_NAME_DECORATION`** = `re.compile('\\s*(?:\\(.*?\\)|\\d{1,2}:\\d{2}\\s*(?:AM|PM)?|·.*)\\s*$', re.IGNORECASE)`

**`_MEET_CODE_TITLE`** = `re.compile('(?<![\\w-])meet\\s*[-–—]\\s*[a-z]{3}-[a-z]{4}-[a-z]{3}\\b', re.IGNORECASE)`

**`_ZOOM_TITLE`** = `re.compile('(?<!\\w)zoom(?:\\s+meeting)?\\b', re.IGNORECASE)`

**`_TEAMS_TITLE`** = `re.compile('(?<!\\w)microsoft\\s+teams\\b', re.IGNORECASE)`

**`_CAPTURE_CHROME`** = `re.compile('\\s*[-–—|]\\s*(?:camera and microphone recording|microphone and camera recording|audio playing|video playing`

**`_BROWSER_PROFILE_SUFFIX`** = `re.compile('\\s*-\\s*[^-|–—]+\\s*\\([a-z0-9.-]+\\.[a-z]{2,}\\)\\s*$', re.IGNORECASE)`

**`_CHROME_ONLY_TITLES`** = `{'zoom meeting', 'zoom', 'google meet', 'microsoft teams', 'teams meeting', 'microsoft teams meeting', 'webex meeting', `

**`_TITLE_SUFFIXES`** = `('google meet', 'microsoft teams', 'teams', 'zoom', 'zoom meeting', 'webex', 'skype', 'slack', 'discord', 'telegram', 'w`

**`_TITLE_SUFFIX_RE`** = `re.compile('\\s*[-–—|•·]\\s*(?:' + '|'.join((re.escape(s) for s in sorted(_TITLE_SUFFIXES, key=len, reverse=True))) + ')`

**`_AI_AGENT_TOKENS`** = `frozenset({'bot', 'chatbot', 'meetbot', 'notebot', 'notetaker', 'note-taker', 'recorder', 'assistant', 'companion'})`

**`_SILENT_RECORDER_TOKENS`** = `frozenset({'notetaker', 'note-taker', 'recorder', 'meetbot', 'notebot'})`

**`_RECORDER_DOMAINS`** = `frozenset({'otter.ai', 'fireflies.ai', 'read.ai', 'fathom.video', 'tldv.io'})`


## class `RosterEntry`

One normalized participant claim.

Decorators: `dataclass(frozen=True)`

- **`display_name`** = `Optional[str]`
- **`email`** = `Optional[str]`
- **`organization`** = `Optional[str]`
- **`kind`** = `EntryKind`
- **`source`** = `str`
- **`person_id`** = `Optional[str]`

## class `MeetingRoster`

The participant list plus the title the prompt may safely show.

Decorators: `dataclass(frozen=True)`

- **`entries`** = `tuple[RosterEntry, ...]`
- **`display_title`** = `Optional[str]`
- **`title_is_window_title`** = `bool`
- **`catalog_person_ids`** = `tuple[str, ...]`

## Functions

### `clean_display_title(title: Optional[str], *, screen_derived: bool, platform: Optional[str] = None) -> Optional[str]`

Normalize a meeting title for display.

Calendar titles pass through untouched. Screen-derived titles are window
titles: bidi marks and unread counters, capture/browser chrome, and
conferencing signatures are normalized to a canonical ``<App> call`` name —
``Telegram call: <chat>`` only when the platform really is Telegram, so an
arbitrary chat app is never tagged as Telegram. A title that is nothing
but chrome returns None rather than a fake name.

### `looks_like_ai_agent_name(name: Optional[str]) -> bool`

Whether the roster would classify a bare name (no email, no catalog entry) as an AI agent.

### `is_silent_recorder(entry: RosterEntry) -> bool`

A note-taking bot: present on the call, never a voice on it.

### `normalize_meeting_participants(context: Optional[CalendarMeetingContext], source: Optional[Union[ConversationSource, str]], owner_name: Optional[str], owner_emails: Iterable[str], people: Iterable[Mapping[str, Any]], *, exact_people_match: bool = False) -> MeetingRoster`

Build the factual roster the prompt and post-validator share.

``context`` is the resolved meeting context (may be None for a desktop
meeting capture with no calendar/screen identity — the roster then carries
only the owner, if the owner is known). ``source`` is the conversation
source; it only backs the per-entry provenance label when the context
itself lacks a ``calendar_source``.

### `bind_speakers_with_roster(speaker_names: dict[Any, Optional[str]], roster: MeetingRoster, desktop_meeting_capture: bool) -> None`

Mutate ``speaker_names`` per the roster binding rules.

On a desktop meeting capture the remote channel is mixed audio: when more
than one remote participant could share it, every remote-bound cluster is
demoted to ``?`` first and no binding runs — the channel can carry several
people, so any remote attribution would be a guess.

Otherwise a cluster earns a name only under the strict guard: exactly one
unresolved cluster AND exactly one unbound named non-owner human AND no AI
agent and no nameless human on the roster (either could be the cluster's
true identity).

A silent recorder (a note-taking bot: present on the call, never a voice)
is not a candidate identity for any cluster, so it neither mixes the remote
channel nor blocks binding. Every other agent does both.

## Internal functions

### `_strip_bidi(value: str) -> str`

### `_clean_whitespace(value: str) -> str`

### `_clean_person_name(name: Optional[str]) -> Optional[str]`

### `_first_token(name: Optional[str]) -> str`

### `_surname_token(name: Optional[str]) -> str`

### `_surname_compatible(a: str, b: str) -> bool`

Surname exact, prefix, or OCR-fragment match — covers truncation like
'David ZI' next to 'David Zing'. A real conflicting surname (Smith vs
Zhang) is a different person; a one- or two-letter fragment only shares
the initial.

### `_email_domain(email: Optional[str]) -> str`

### `_email_local(email: Optional[str]) -> str`

### `_is_freemail_domain(domain: str) -> bool`

### `_name_tokens(name: Optional[str]) -> list[str]`

### `_looks_ai_agent(name: Optional[str], email: Optional[str], person: Optional[Mapping[str, Any]]) -> bool`

### `_person_emails(person: Mapping[str, Any]) -> set[str]`

### `_person_names(person: Mapping[str, Any]) -> set[str]`

### `_person_org(person: Mapping[str, Any]) -> Optional[str]`

### `_resolve_person(name: Optional[str], email: Optional[str], people: list[Mapping[str, Any]], *, exact_only: bool = False) -> Optional[Mapping[str, Any]]`

Resolve a participant to a people-catalog entry, precision first.

Email match wins. Name match requires an exact first token plus a
surname-compatible second token; a first-name-only participant only
resolves when exactly one catalog entry carries that first token — two
different-surnamed people sharing it must never be merged into one person.

### `_better_name(a: Optional[str], b: Optional[str]) -> Optional[str]`

### `_merge_entries(entries: list[RosterEntry]) -> list[RosterEntry]`

Dedupe aliases that share an email or a resolved person_id, keeping the
best display name and the richest fields.
