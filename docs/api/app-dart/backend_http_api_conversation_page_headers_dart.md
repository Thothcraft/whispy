# `conversation_page_headers.dart`

<small>`backend/http/api/conversation_page_headers.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/conversation_page_headers.dart)</small>

## class `ConversationPageHeaders`

Pagination facts `GET /v1/conversations` sends in headers, so the list body keeps its shape.

[hasMore] is the server's own end-of-list answer: a page cut short by a run of hidden rows still
has more behind it, so a short page is not the end. [nextCursor] resumes after the last row read;
it is present only where the server's cursor is enabled. Both are null from an older server.

### `parse(Map<String, String> headers)`
