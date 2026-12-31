# `mcp_api.dart`

<small>`backend/http/api/mcp_api.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/mcp_api.dart)</small>

## class `McpApi`

### `getMcpApiKeys()`

### `_defaultKeyScopes()`

### `getOauthGrants()`

The OAuth grants apps such as ChatGPT hold on this account, newest first. Each is a raw map
(`id`, `client_id`, `scopes`, `revoked_at`, `status`, ...), revoked ones included.

### `revokeOauthGrant(String grantId)`

### `deleteMcpApiKey(String keyId)`
