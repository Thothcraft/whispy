# `memories.dart`

<small>`backend/http/api/memories.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/memories.dart)</small>

## enum `MemoriesFetchFailureReason`

Why a [GetMemoriesResult] is not a successful read.

## class `GetMemoriesResult`

Result of [getMemories], carrying whether server-side device_scope was supported
and whether the response was a partial page due to request-budget exhaustion.

[ok] is true only for a decoded 200. An empty [memories] list with [ok] false
is a failed fetch, not "the account has no memories".

## class `GetLedgerHistoryResult`

## class `EditMemoryResult`

## class `RevertMemoryResult`

## Functions

### `_decodeMemoriesResponse(String body)`

### `_nextMemoryCursor(http.Response? response)`

### `deleteAllMemoriesServer()`

### `editMemoryServer(String memoryId, String value)`

### `updateMemoryBaselineServer(String memoryId, bool value)`

### `reviewMemoryServer(String memoryId, bool value)`

Record an explicit user decision for a canonical memory/ledger row.

This uses the existing canonical review mutation rather than inventing a
client-side ledger authority. A negative decision removes the row from
prompt/search projections; a positive decision restores its review state.
