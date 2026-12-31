# `utils.integrations_registry`

<small>`utils/integrations_registry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/integrations_registry.py)</small>

Single source of truth for integration capabilities and connection providers.

**`GOOGLE_CALENDAR_SCOPE`** = `'https://www.googleapis.com/auth/calendar'`

**`GOOGLE_CONTACTS_SCOPES`** = `('https://www.googleapis.com/auth/contacts.readonly', 'https://www.googleapis.com/auth/contacts.other.readonly')`

**`GMAIL_READ_SCOPE`** = `'https://www.googleapis.com/auth/gmail.readonly'`


## Functions

### `resolve_integration_provider(key: str) -> Optional[Tuple[str, Dict[str, Any]]]`

Resolve a provider key or capability to its connection provider.

### `oauth_scopes(provider: Dict[str, Any]) -> Tuple[str, ...]`

Derive one OAuth scope bundle from the provider's declared capabilities.

This is the single definition of what the Google consent screen asks for.
`google_utils.GOOGLE_OAUTH_SCOPES` — which `google_integration_has_scope`
checks stored grants against — is derived from this, so the scopes requested
and the scopes enforced cannot drift apart. Adding a capability here widens
the consent request, so treat any addition as a user-consent change.

Scopes listed in `consent_pending_scopes` are excluded: they are declared but
not yet approved by Google, so requesting them would trip the "unverified app"
screen. They stay resolvable as capabilities but are never sent on the wire.

### `oauth_authorization_query(provider: Dict[str, Any]) -> Dict[str, str]`

Build provider OAuth query parameters with the derived scope bundle.
