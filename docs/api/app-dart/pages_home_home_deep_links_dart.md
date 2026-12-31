# `home_deep_links.dart`

<small>`pages/home/home_deep_links.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/home_deep_links.dart)</small>

## class `HomeDeepLink`

### `parse(String? route)`

### `parseItemList(String query)`

The `(kind, id)` pairs of an `/items` query in the order they appear: repeated keys, one per
item, kinds from [itemLinkKinds]. Unknown keys, ids outside [itemLinkIdPattern], and repeats
are dropped, and the list stops at [maxListItems].

## Functions

### `_resolveIndexedMemoryById(String id)`

The backend has no memory-by-id read endpoint. Walk its owner-wide All
cursor, independent of the active Memories view or device filter. Incomplete
reads never turn an unseen id into a claim that the memory was deleted.

### `_prepareChat(BuildContext context, String? id)`
