# `recent_changes_page.dart`

<small>`pages/review/recent_changes_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/review/recent_changes_page.dart)</small>

## class `RecentChangesPage extends StatefulWidget`

What Omi changed on its own in the last 30 days, grouped by day. Each row shows the change's
title with Undo, and opens every place it landed, in context. A back-office screen reached from
Review; nothing here is pushed at the user.

## class `_RecentChangesPageState extends State<RecentChangesPage>`

### `initState()`

### `dispose()`

### `_update(VoidCallback change)`

### `setState(()`

### `_refresh()`

### `_more()`

### `_setUndone(List<ReviewChange> changes, bool undone)`

Sets [undone] on each change in turn. There is no bulk endpoint; a failure leaves the rest
applied and returns how many failed.

### `_toggleOne(ReviewChange change)`

### `_toggleGroup(RecentChangeGroup group)`

### `_findGroup(String key)`

### `_openConversation(BuildContext context, String conversationId)`

### `_openGroup(RecentChangeGroup group)`

### `build(BuildContext context)`

## Functions

### `_sectionLabel(BuildContext context, RecentChangeSection section)`

### `reviewChangeIcon(ReviewChangeKind kind) => switch (kind)`

The glyph a change of [kind] wears wherever Omi's own changes are listed.
