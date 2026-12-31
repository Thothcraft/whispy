# `utils.chat_rating_triage`

<small>`utils/chat_rating_triage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/chat_rating_triage.py)</small>

Extract classifiable fields from a rated chat message without reading user text.

`metadata.continuityKey` already encodes `notification:<kind>:<uuid>` in plaintext.
Copying the parsed kind (and `app_id`) onto the analytics row is what makes
thumbs-downs triageable after the message is encrypted or deleted.

**`RATING_REASON_CODES`** = `frozenset({'not_about_me', 'already_done', 'wrong_facts', 'bad_timing', 'not_useful', 'other', 'too_verbose', 'incorrect`

**`RATING_REASON_PATTERN`** = `'^(' + '|'.join(sorted(RATING_REASON_CODES)) + ')$'`

**`_NOTIFICATION_KEY_RE`** = `re.compile('^notification:(?:(?P<kind>[A-Za-z0-9_]+):)?(?P<id>[0-9a-fA-F-]{8,})$')`


## Functions

### `parse_notification_kind(metadata: Any = None, client_message_id: str | None = None) -> str | None`

Return the notification kind encoded in continuityKey, or None.

### `extract_rating_triage_fields(message: Any) -> dict[str, str]`

Identifiers/enums only — never user-authored strings.

### `normalize_rating_reason(reason: str | None) -> str | None`

## Internal functions

### `_continuity_key(metadata: Any) -> str | None`

### `_as_mapping(value: Any) -> Mapping[str, Any]`
