# `knowledge_graph_api.dart`

<small>`backend/http/api/knowledge_graph_api.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/knowledge_graph_api.dart)</small>

## class `KnowledgeGraphApi`

### `prebuildForOnboarding()`

Optional onboarding warm-up. Only a successfully read empty legacy graph
may schedule a rebuild; canonical graphs are derived on read.
Read failures (including a replaced session) propagate to onboarding's
best-effort boundary. They are not evidence that legacy recovery is safe.

## class `KnowledgeGraphCursorExpired implements Exception`

A graph revision changed between pages. Restart the read, never rebuild it.

## class `KnowledgeGraphSessionChanged implements Exception`

## Functions

### `mergeKnowledgeGraphPages(Map<String, dynamic> earlier, Map<String, dynamic> page)`

Merge only server-authored records. Catalog entries remain separate from
graph entities: a memory's existence does not establish a relationship.

### `records(String key)`
