# `utils.external_oauth.fake_provider`

<small>`utils/external_oauth/fake_provider.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_oauth/fake_provider.py)</small>

Deterministic fake provider for lifecycle and consumer conformance tests.

## class `FakeOAuthProvider`

### `__init__(self, *, scopes: frozenset[str], subject: str = 'provider-subject-1')`

### `authorization_url(self, *, state: str, code_challenge: str, nonce: str) -> str`

### `async exchange_code(self, *, code: str, code_verifier: str, expected_nonce: str) -> TokenGrant`

### `async refresh(self, *, refresh_token: bytes) -> TokenGrant`

### `async revoke(self, *, token: bytes) -> None`

**Internal methods**

### `_grant(self, refresh_token: Optional[bytes]) -> TokenGrant`
