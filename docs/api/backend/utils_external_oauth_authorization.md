# `utils.external_oauth.authorization`

<small>`utils/external_oauth/authorization.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_oauth/authorization.py)</small>

Two-authority authorization composition for semantic provider operations.

## class `RepositoryAuthorizationComposer`

### `__init__(self, *, repository: ExternalConnectionRepository, product_capability_check: ProductCapabilityCheck)`

### `async authorize(self, *, external_owner_id: str, connector: Connector, capability: Capability, operation_id: str) -> SecretLeaseContext`
