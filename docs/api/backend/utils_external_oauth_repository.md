# `utils.external_oauth.repository`

<small>`utils/external_oauth/repository.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_oauth/repository.py)</small>

Repository fake that executes the production CAS/cardinality contract.

## class `InMemoryExternalConnectionRepository`

Concurrency-capable fake. Firestore implementation must preserve these CAS rules.

### `__init__(self)`

### `async create_pending(self, connection: Connection, attempt: ConsentAttempt) -> None`

### `async consume_attempt(self, *, state_hash: str, now: datetime) -> AttemptConsumeResult`

### `async finish_attempt(self, state_hash: str, result: str) -> None`

### `async activate(self, *, attempt: ConsentAttempt, grant: TokenGrant, effective_scope_digest: str, secret_id: str) -> Connection`

### `async get(self, *, external_owner_id: str, connector: Connector) -> Optional[Connection]`

### `async transition(self, *, connection_id: str, generation: int, target: ConnectionState, reason: Optional[str] = None, disposition: Optional[RevocationDisposition] = None, admin_clearance: bool = False) -> Connection`

### `async active_secret_id(self, *, connection_id: str, generation: int) -> str`
