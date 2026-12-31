# `api_result.dart`

<small>`backend/http/api_result.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api_result.dart)</small>

## enum `ApiProblemKind`

## class `ApiProblem`

## class `ApiSuccess <T> extends ApiResult<T>`

## class `ApiFailure <T> extends ApiResult<T>`

## class `ApiRequest`

## class `ApiExecutionSeams`

I/O seams into the shared production execution path, including 401 replay.
Explicit execution never resolves auth/header/transport globals.

## Functions

### `_kindForStatus(int statusCode) => switch (statusCode)`

### `parseApiRetryAfter(http.Response response, DateTime Function() now)`

### `_boundedDetail(String body)`
