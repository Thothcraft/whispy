# `item_list_sheet.dart`

<small>`pages/home/item_list_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/item_list_sheet.dart)</small>

## class `ItemListEntry`

## class `ItemListLoader`

Loads the rows of an `/items` list. Each lookup returns null for an item that is gone or
belongs to someone else; the row then says so instead of failing the whole list.

### `load(List<ItemLinkRef> items)`

One future per item, in list order. Rows resolve independently, so a slow memory walk does
not hold back the conversations above it.

### `uidAtOpen()`

### `Function() ownerIsCurrent)`

### `_defaultTask(String id, String? uid, bool Function() ownerIsCurrent)`

## class `ItemListSheet extends StatefulWidget`

The body of the `/items` sheet: one card per item in the chat chip style for its kind, a
loading row until that item resolves, and a muted "No longer available" row for an item that is
gone or not the reader's.

## class `_ItemListSheetState extends State<ItemListSheet>`

### `initState()`

### `build(BuildContext context)`

## class `_ItemListRow extends StatelessWidget`

### `build(BuildContext context)`

### `final(IconData icon, String label) = switch (ref.kind)`

### `_title(BuildContext context, ItemListEntry entry)`

## Functions

### `openItemListEntry(BuildContext context, ItemListEntry entry)`
