# `utils.external_oauth.vault`

<small>`utils/external_oauth/vault.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_oauth/vault.py)</small>

Application-level envelope-encryption custody with purpose-bound leases.

The executor intentionally has no default KMS or persistence implementation.
Production construction must inject reviewed adapters; missing adapters cannot
fall back to plaintext or a local key.

**`T`** = `TypeVar('T')`


## class `KeyWrapper(Protocol)`

### `key_version(self) -> str`

`@property`

### `async wrap(self, dek: bytes) -> bytes`

### `async unwrap(self, wrapped_dek: bytes, *, key_version: str) -> bytes`

## class `SecretVersionStore(Protocol)`

### `async put(self, secret: EncryptedSecretVersion) -> None`

### `async get(self, secret_id: str) -> EncryptedSecretVersion`

### `async destroy(self, secret_id: str) -> None`

## class `EnvelopeSecretExecutor`

### `__init__(self, *, key_wrapper: KeyWrapper, store: SecretVersionStore, authorize: LeaseAuthorizer)`

### `async create(self, *, binding: SecretBinding, plaintext: bytes) -> EncryptedSecretVersion`

### `async with_secret_lease(self, *, secret_id: str, context: SecretLeaseContext, operation: SecretOperation[T]) -> T`

### `async destroy(self, *, secret_id: str, context: SecretLeaseContext) -> None`

## class `InMemoryCiphertextStore`

Ciphertext-only fake used by conformance tests; never a runtime default.

### `__init__(self)`

### `async put(self, secret: EncryptedSecretVersion) -> None`

### `async get(self, secret_id: str) -> EncryptedSecretVersion`

### `async destroy(self, secret_id: str) -> None`

## Functions

### `binding_aad(binding: SecretBinding) -> bytes`
