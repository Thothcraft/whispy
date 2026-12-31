# `utils.external_oauth.service`

<small>`utils/external_oauth/service.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_oauth/service.py)</small>

Provider-neutral authorization lifecycle orchestration.

**`CONSENT_TTL`** = `timedelta(minutes=10)`


## class `ExternalOAuthService`

Lifecycle logic independent of FastAPI, Firestore, Google, and KMS.

### `__init__(self, *, repository: ExternalConnectionRepository, secrets_executor: ExternalSecretExecutor, providers: dict[Connector, OAuthProviderPort])`

### `async start(self, *, external_owner_id: str, connector: Connector, fixed_return_target_id: str, now: datetime | None = None) -> AuthorizationStart`

### `async callback(self, *, raw_state: str, code: str, now: datetime | None = None) -> str`

Consume once and return a sanitized completion class.

Replays and concurrent losers never exchange a code. They receive the
already-sanitized terminal result, or ``callback_already_claimed`` while
the winner is still completing.

## Internal functions

### `_state_hash(raw_state: str) -> str`

### `_pkce_challenge(verifier: str) -> str`

### `_serialize_grant(grant: TokenGrant) -> bytes`
