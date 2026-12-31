# `imports.dart`

<small>`backend/http/api/imports.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/imports.dart)</small>

## enum `ImportJobStatus`

Import job status enum matching the backend

### `fromString(String status)`

## enum `ImportJobSource`

Which importer created a job. Jobs from before the server reported it were
all Limitless imports; an importer this build does not know is [other].

### `fromWire(String? value)`

## class `ImportJobResponse`

Import job response model

### `fromGeneratedWireJsonList(String body)`

Generated-backed list parser for top-level array responses (e.g. GET
v1/import/jobs). Routes the raw JSON through the generated wire DTO so
the inventory gate classifies this decode site as generated-backed.

## class `ImportStartResult`

The outcome of starting an import: the job to poll, or why it was refused: the
file was too large to send, or the server's status code and plain-text `detail`.

## Functions

### `deleteLimitlessConversations()`

Delete all Limitless conversations
Returns the number of deleted conversations, or null on error
