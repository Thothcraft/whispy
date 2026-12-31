# `utils.retrieval.tools.google_utils`

<small>`utils/retrieval/tools/google_utils.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/google_utils.py)</small>

Shared utilities for Google OAuth integrations (Calendar, Gmail, etc.).

**`GOOGLE_INTEGRATION_KEY`** = `'google_calendar'`

**`GMAIL_READONLY_SCOPE`** = `GMAIL_READ_SCOPE`

**`GOOGLE_OAUTH_SCOPES`** = `oauth_scopes(INTEGRATION_PROVIDERS[GOOGLE_INTEGRATION_KEY])`


## Functions

### `google_integration_has_scope(integration: Optional[Dict[str, Any]], scope: str) -> bool`

Whether a stored Google integration was granted `scope`.

Grants created before a scope was requested have no `granted_scopes` field, so
they read as not granted and the user is asked to reconnect.

### `async refresh_google_token(uid: str, integration: dict[str, Any], *, integration_name: str = GOOGLE_CALENDAR, integration_key: str = 'google_calendar') -> Optional[str]`

Refresh Google access token using refresh token.
Works for both Calendar and Gmail since they use the same OAuth.

Args:
    uid: User ID
    integration: Integration dict containing refresh_token
    integration_name: Product-visible provider name for telemetry.
    integration_key: Stored integration key to update after refresh.

Returns:
    New access token or None if refresh failed

## Internal functions

### `async _mark_google_integration_reauth_required(uid: str, integration: dict[str, Any], integration_key: str, reason: str) -> None`
