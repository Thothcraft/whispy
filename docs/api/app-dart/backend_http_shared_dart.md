# `shared.dart`

<small>`backend/http/shared.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/shared.dart)</small>

## class `ApiClient`

### `dispose()`

## class `AuthTokenUnavailableException implements Exception`

## class `ApiStreamingSeams`

## Functions

### `isTransientNetworkError(Object e)`

### `ensureCurrentOwner()`

### `normalizeOmiApiUrlForHostMatch(String url)`

### `_isRequiredAuthCheck(String url)`

### `shouldAttachOmiCredentials(String url)`

### `_discardStaleResponse(http.StreamedResponse response)`

### `_drainStreamedResponse(http.StreamedResponse response)`

### `_checkClockSkewResponse(http.Response response)`

### `accountDeletionStatusOf(String body)`

The wipe status carried by a deleted-account 403 body, or null when
[body] is any other response.

### `expireIfCurrent(AuthSessionExpiredEvent event)`

### `isOmiListTruncated(http.Response? response)`

Reads the Omi list-truncation header from a backend response.

The header name is case-insensitive because `package:http` may preserve
the server's casing, and the value is the literal string `"true"`.

### `_sseBlocks(Stream<List<int>> byteStream)`

### `_classifyStreamError(Object e)`

### `_streamErrorOrThrow(http.StreamedResponse response)`
