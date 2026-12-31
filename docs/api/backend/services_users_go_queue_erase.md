# `services.users.go_queue_erase`

<small>`services/users/go_queue_erase.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/users/go_queue_erase.py)</small>

Call the tenant erase barrier from the authenticated Python deletion executor.

**`_NETWORK_AVAILABILITY_ERRORS`** = `{errno.ECONNABORTED, errno.ECONNREFUSED, errno.ECONNRESET, errno.EHOSTDOWN, errno.EHOSTUNREACH, errno.ENETDOWN, errno.EN`

**`_RETRYABLE_WORKER_HTTP_STATUSES`** = `frozenset({408, 429, 502, 503, 504})`

**`RECOVERY_QUEUE_ID_SQL`** = `"\nSELECT pg_catalog.encode(pg_catalog.sha256(pg_catalog.convert_to(pg_catalog.concat_ws(':',\n    control.system_identi`


## class `EraseUnavailable(RuntimeError)`

The service could not confirm a committed erase.

## class `EraseRejected(RuntimeError)`

Integrity or authorization error. Never use database recovery.

## class `_EraseHTTPResponse(http.client.HTTPResponse)` *(internal)*

### `begin(self) -> None`

## Functions

### `go_queue_erase_required() -> bool`

Use the rollout value rendered into every deletion runtime at deploy time.

### `require_committed_erase(uid: str, job_id: str, token: str, owns_claim: Callable[[], datetime], remote_inflight: Callable[[bool], None]) -> None`

## Internal functions

### `_oidc_token(audience: str) -> str`

### `_raise_transport_error(error: OSError) -> NoReturn`

### `_erase_at_worker(uid: str, job_id: str, claim: str) -> None`

### `async _recover_erase(dsn: str, schema: str, uid: str, expires: datetime, expected_queue_id: str) -> str`

### `_erase_at_postgres(uid: str, expires: datetime) -> str | None`
