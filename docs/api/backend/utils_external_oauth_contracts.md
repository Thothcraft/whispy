# `utils.external_oauth.contracts`

<small>`utils/external_oauth/contracts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_oauth/contracts.py)</small>

Provider-neutral contracts for delegated external authorization.

**`T`** = `TypeVar('T')`


## class `Connector(str, Enum)`

- **`GOOGLE_CALENDAR`** = `'google_calendar'`
- **`GMAIL`** = `'gmail'`

## class `Capability(str, Enum)`

- **`CALENDAR_EVENTS_READ`** = `'calendar.events.read'`
- **`MAIL_MESSAGES_READ`** = `'mail.messages.read'`

## class `ConnectionState(str, Enum)`

- **`PENDING_CONSENT`** = `'pending_consent'`
- **`ACTIVE`** = `'active'`
- **`REAUTH_REQUIRED`** = `'reauth_required'`
- **`BLOCKED_BY_ADMIN`** = `'blocked_by_admin'`
- **`REVOKE_PENDING`** = `'revoke_pending'`
- **`REVOCATION_FAILED`** = `'revocation_failed'`
- **`DELETION_PENDING`** = `'deletion_pending'`
- **`REVOKED`** = `'revoked'`
- **`CANCELLED`** = `'cancelled'`
- **`EXPIRED`** = `'expired'`

## class `RevocationDisposition(str, Enum)`

- **`PROVIDER_CONFIRMED_REVOKE`** = `'provider_confirmed_revoke'`
- **`PROVIDER_ALREADY_INVALID`** = `'provider_already_invalid'`
- **`SECURITY_APPROVED_DECOMMISSION`** = `'security_approved_decommission'`
- **`DELETION_DEADLINE_DESTROYED`** = `'upstream_revoke_unconfirmed_credentials_destroyed'`

## class `SecretPurpose(str, Enum)`

- **`CALLBACK_EXCHANGE`** = `'callback_exchange'`
- **`READ`** = `'read'`
- **`REFRESH`** = `'refresh'`
- **`REVOKE`** = `'revoke'`
- **`REWRAP`** = `'rewrap'`

## class `ProviderErrorKind(str, Enum)`

- **`RETRYABLE`** = `'retryable'`
- **`INVALID_GRANT`** = `'invalid_grant'`
- **`ADMIN_POLICY`** = `'admin_policy_enforced'`
- **`ACCESS_DENIED`** = `'access_denied'`
- **`SCOPE_MISMATCH`** = `'scope_mismatch'`
- **`ACCOUNT_MISMATCH`** = `'provider_account_mismatch'`
- **`CONFIGURATION`** = `'configuration_error'`

## class `ExternalOAuthError(RuntimeError)`

Typed, content-free failure safe to classify and count.

### `__init__(self, kind: ProviderErrorKind, safe_code: str)`

## class `ProviderPrincipal`

Decorators: `dataclass(frozen=True)`

- **`subject`** = `str`
- **`masked_identity`** = `str`

## class `TokenGrant`

Decorators: `dataclass(frozen=True)`

- **`access_token`** = `bytes`
- **`refresh_token`** = `Optional[bytes]`
- **`effective_scopes`** = `frozenset[str]`
- **`expires_at`** = `Optional[datetime]`
- **`principal`** = `ProviderPrincipal`

## class `Connection`

Decorators: `dataclass(frozen=True)`

- **`connection_id`** = `str`
- **`external_owner_id`** = `str`
- **`connector`** = `Connector`
- **`grant_family`** = `str`
- **`provider`** = `str`
- **`client_alias`** = `str`
- **`state`** = `ConnectionState`
- **`generation`** = `int`
- **`scope_registry_revision`** = `str`
- **`effective_scope_digest`** = `Optional[str]`
- **`provider_subject`** = `Optional[str]`
- **`masked_identity`** = `Optional[str]`
- **`deletion_epoch`** = `int`
- **`reauth_reason`** = `Optional[str]`

## class `ConsentAttempt`

Decorators: `dataclass(frozen=True)`

- **`attempt_id`** = `str`
- **`connection_id`** = `str`
- **`external_owner_id`** = `str`
- **`state_hash`** = `str`
- **`connector`** = `Connector`
- **`client_alias`** = `str`
- **`requested_scope_digest`** = `str`
- **`generation`** = `int`
- **`fixed_return_target_id`** = `str`
- **`expires_at`** = `datetime`
- **`encrypted_pkce_verifier_ref`** = `str`
- **`consumed_at`** = `Optional[datetime]`
- **`terminal_result`** = `Optional[str]`

## class `AttemptConsumeResult`

Decorators: `dataclass(frozen=True)`

- **`attempt`** = `ConsentAttempt`
- **`claimed`** = `bool`

## class `SecretBinding`

Decorators: `dataclass(frozen=True)`

- **`external_owner_id`** = `str`
- **`connection_id`** = `str`
- **`provider`** = `str`
- **`client_alias`** = `str`
- **`generation`** = `int`
- **`secret_version`** = `int`

## class `SecretLeaseContext`

Decorators: `dataclass(frozen=True)`

- **`connection_id`** = `str`
- **`generation`** = `int`
- **`deletion_epoch`** = `int`
- **`operation_id`** = `str`
- **`purpose`** = `SecretPurpose`

## class `EncryptedSecretVersion`

Decorators: `dataclass(frozen=True)`

- **`secret_id`** = `str`
- **`binding`** = `SecretBinding`
- **`ciphertext`** = `bytes`
- **`nonce`** = `bytes`
- **`wrapped_dek`** = `bytes`
- **`kms_key_version`** = `str`
- **`aad_digest`** = `str`
- **`status`** = `str`

## class `AuthorizationStart`

Decorators: `dataclass(frozen=True)`

- **`authorization_url`** = `str`
- **`attempt_id`** = `str`
- **`expires_at`** = `datetime`

## class `ConnectionStatus`

Decorators: `dataclass(frozen=True)`

- **`connector`** = `Connector`
- **`connected`** = `bool`
- **`state`** = `Optional[ConnectionState]`
- **`reauth_required`** = `bool`

## class `MailMessage`

Decorators: `dataclass(frozen=True)`

- **`message_id`** = `str`
- **`thread_id`** = `str`
- **`sender`** = `str`
- **`subject`** = `str`
- **`snippet`** = `str`
- **`received_at`** = `datetime`

## class `CalendarEvent`

Decorators: `dataclass(frozen=True)`

- **`event_id`** = `str`
- **`calendar_id`** = `str`
- **`title`** = `str`
- **`starts_at`** = `datetime`
- **`ends_at`** = `datetime`
- **`attendee_count`** = `int`

## class `OAuthProviderPort(Protocol)`

### `authorization_url(self, *, state: str, code_challenge: str, nonce: str) -> str`

### `async exchange_code(self, *, code: str, code_verifier: str, expected_nonce: str) -> TokenGrant`

### `async refresh(self, *, refresh_token: bytes) -> TokenGrant`

### `async revoke(self, *, token: bytes) -> None`

## class `ExternalConnectionRepository(Protocol)`

### `async create_pending(self, connection: Connection, attempt: ConsentAttempt) -> None`

### `async consume_attempt(self, *, state_hash: str, now: datetime) -> AttemptConsumeResult`

### `async finish_attempt(self, state_hash: str, result: str) -> None`

### `async activate(self, *, attempt: ConsentAttempt, grant: TokenGrant, effective_scope_digest: str, secret_id: str) -> Connection`

### `async get(self, *, external_owner_id: str, connector: Connector) -> Optional[Connection]`

### `async transition(self, *, connection_id: str, generation: int, target: ConnectionState, reason: Optional[str] = None, disposition: Optional[RevocationDisposition] = None, admin_clearance: bool = False) -> Connection`

## class `ExternalSecretExecutor(Protocol)`

### `async create(self, *, binding: SecretBinding, plaintext: bytes) -> EncryptedSecretVersion`

### `async with_secret_lease(self, *, secret_id: str, context: SecretLeaseContext, operation: SecretOperation[T]) -> T`

### `async destroy(self, *, secret_id: str, context: SecretLeaseContext) -> None`

## class `ExternalAuthorizationComposer(Protocol)`

### `async authorize(self, *, external_owner_id: str, connector: Connector, capability: Capability, operation_id: str) -> SecretLeaseContext`

## class `MailReadPort(Protocol)`

### `async list_messages(self, *, external_owner_id: str, limit: int = 25) -> Sequence[MailMessage]`

## class `CalendarReadPort(Protocol)`

### `async list_events(self, *, external_owner_id: str, starts_after: datetime, ends_before: datetime, limit: int = 100) -> Sequence[CalendarEvent]`

## class `AuditEvent`

Decorators: `dataclass(frozen=True)`

- **`event_type`** = `str`
- **`connection_id`** = `str`
- **`generation`** = `int`
- **`operation_id`** = `str`
- **`occurred_at`** = `datetime`
- **`attributes`** = `Mapping[str, str]`
