# `memory_graph_identity.dart`

<small>`utils/memory_graph_identity.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/memory_graph_identity.dart)</small>

## Functions

### `memoryGraphIsUserNode(Map<dynamic, dynamic> node)`

Share owner identity between read recovery and drawing. The canonical graph
reserves ID "user"; "user-node" and explicit type "user" are the existing
legacy presentation contract. Labels/profile names do not prove identity.

### `memoryGraphPrimaryOwnerId(Iterable<dynamic> nodes)`

Prefer canonical identity even when an alias appears first (or the owner is
beyond the canvas bound). Stable legacy selection avoids response-order drift.
