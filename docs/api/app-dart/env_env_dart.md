# `env.dart`

<small>`env/env.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/env/env.dart)</small>

## class `Env`

### `overrideApiBaseUrl(String url)`

### `clearApiBaseUrlOverride()`

### `clearApiBaseUrlOverrideForTesting()`

### `armDebugJourneyCredentialTrust()`

Arms the debug-only fixture trust registry. The hermetic journey boot is
the only caller. Release and profile builds assert and leave the registry
disarmed, so a user-configured backend override never receives Omi
credentials through this path. [clearApiBaseUrlOverride] disarms it.

### `addDebugTrustedAuthority(String host)`

Registers a loopback fixture host while [armDebugJourneyCredentialTrust]
is armed. Non-loopback hosts are refused, including custom backends.

### `_disarmDebugJourneyCredentialTrust()`

### `debugTrustedFixtureAuthority(Uri uri)`

True when [uri] is the loopback fixture currently installed as the API
override. A different host, port, or scheme is not the fixture, and a
later [overrideApiBaseUrl] disarms the registry entirely.

### `_debugJourneyWebScheme(String scheme)`

### `validateProfilePairing()`

### `_isLocalDevelopmentApi(normalized)))`

## class `EnvFields`
