# `utils.external_oauth.google_reads`

<small>`utils/external_oauth/google_reads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_oauth/google_reads.py)</small>

Google REST semantic read adapters.

These adapters accept only Omi product vocabulary and return normalized DTOs.
The provider token is injected inside a purpose-bound secret lease and never
returned to a route or caller.

**`GMAIL_MESSAGES_URL`** = `'https://gmail.googleapis.com/gmail/v1/users/me/messages'`

**`CALENDAR_EVENTS_URL`** = `'https://www.googleapis.com/calendar/v3/calendars/primary/events'`

**`MAX_PROVIDER_RESPONSE_BYTES`** = `2 * 1024 * 1024`


## class `CredentialLocator(Protocol)`

### `async active_secret_id(self, *, connection_id: str, generation: int) -> str`

## class `GoogleMailReadAdapter`

### `__init__(self, *, authorization: ExternalAuthorizationComposer, secrets_executor: ExternalSecretExecutor, credential_locator: CredentialLocator, http: httpx.AsyncClient)`

### `async list_messages(self, *, external_owner_id: str, limit: int = 25) -> Sequence[MailMessage]`

## class `GoogleCalendarReadAdapter`

### `__init__(self, *, authorization: ExternalAuthorizationComposer, secrets_executor: ExternalSecretExecutor, credential_locator: CredentialLocator, http: httpx.AsyncClient)`

### `async list_events(self, *, external_owner_id: str, starts_after: datetime, ends_before: datetime, limit: int = 100) -> Sequence[CalendarEvent]`

## Internal functions

### `_google_datetime(value: str) -> datetime`

### `_access_token(secret: memoryview) -> str`

### `_bounded_json(response: httpx.Response) -> Mapping[str, Any]`
