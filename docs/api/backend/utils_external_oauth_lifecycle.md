# `utils.external_oauth.lifecycle`

<small>`utils/external_oauth/lifecycle.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_oauth/lifecycle.py)</small>

Executable external-connection lifecycle and retry policy.

**`DISCONNECT_RETENTION_DEADLINE`** = `timedelta(days=7)`

**`ACCOUNT_DELETION_REVOKE_DEADLINE`** = `timedelta(hours=24)`

**`REVOCATION_RETRY_DELAYS`** = `(timedelta(minutes=1), timedelta(minutes=5), timedelta(minutes=30), timedelta(hours=2), timedelta(hours=6))`

**`REVOCATION_STEADY_RETRY`** = `timedelta(hours=6)`

**`REVOCATION_ESCALATION_AFTER`** = `timedelta(hours=2)`

**`TERMINAL_STATES`** = `frozenset({ConnectionState.REVOKED, ConnectionState.CANCELLED, ConnectionState.EXPIRED})`


## class `TransitionDecision`

Decorators: `dataclass(frozen=True)`

- **`increments_generation`** = `bool`
- **`secret_use`** = `str`

## Functions

### `transition_decision(source: ConnectionState, target: ConnectionState, *, disposition: RevocationDisposition | None = None, admin_clearance: bool = False) -> TransitionDecision`

### `revocation_retry_delay(attempt: int) -> timedelta`
