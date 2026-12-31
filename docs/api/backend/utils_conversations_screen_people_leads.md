# `utils.conversations.screen_people_leads`

<small>`utils/conversations/screen_people_leads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/screen_people_leads.py)</small>

People the owner's screen named during a conversation: call windows, chats, profile pages. Pure.

Window titles carry the strongest identity evidence a meeting leaves on the Mac:
a Telegram or WhatsApp call window titled with one person, or a LinkedIn profile
opened from the calendar invite just before the call. These are leads for the
notes agent to weigh against the transcript, never attendance facts by themselves.
Only titles and a call-marker check on OCR are read; no OCR text is returned.

**`LEAD_MINUTES_BEFORE`** = `10`

**`MAX_LEADS`** = `8`

**`_LINKEDIN`** = `re.compile('^(?:\\(\\d+\\)\\s*)?(?P<name>[^|]{3,60}?)\\s*\\|\\s*LinkedIn\\b')`

**`_CHAT_SUFFIX`** = `re.compile('\\s*[–-]\\s*\\(\\d+\\)\\s*$')`

**`_MESSENGER_APPS`** = `frozenset({'telegram', 'whatsapp', 'signal', 'messages', 'messenger', 'facetime', 'wechat', 'line', 'discord', 'slack'})`

**`_CALL_MARKERS`** = `('end call', 'leave call', 'hang up', 'ongoing call', 'calling…', 'calling...', 'call in progress')`

**`_KIND_RANK`** = `{'call_window': 0, 'profile_page': 1, 'chat_window': 2}`

**`_NOT_PERSON_WORDS`** = `frozenset('updates alerts support team group bot bots channel home ops status news chat community dev metrics notificati`


## Functions

### `screen_people_leads(rows: Iterable[Any], *, started_at: datetime, finished_at: datetime, owner_names: Sequence[str] = ()) -> list[dict[str, Any]]`

Leads seen from ten minutes before the start to the end, strongest first.

## Internal functions

### `_as_utc(value: Any) -> Optional[datetime]`

### `_clean(text: str) -> str`

### `_person_like(name: str) -> bool`

Two to four capitalized words without digits: a person, not a group, channel or app.

### `_row_lead(row: Mapping[str, Any]) -> Optional[tuple[str, str]]`
