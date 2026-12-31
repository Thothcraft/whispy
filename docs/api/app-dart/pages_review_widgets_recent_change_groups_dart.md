# `recent_change_groups.dart`

<small>`pages/review/widgets/recent_change_groups.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/review/widgets/recent_change_groups.dart)</small>

## enum `RecentChangeSection`

Where a change appears on Recent changes, in screen order.

## class `RecentChangeGroup`

The same change applied in one or more places, shown as one row.

## Functions

### `recentChangeSection(ReviewChange change) => switch (change.editKind)`

### `recentChangeRefLabel(ReviewChangeRef ref)`

A reference label fit to show: never an id standing in for a name.

### `recentChangeSourceTitle(ReviewChange change)`

The title of the conversation (or other source) a change came from, never an id.

### `recentChangeNote(ReviewChange change)`

The verification note, only when it says something the row does not.

### `_groupKey(ReviewChange change, RecentChangeSection section)`

### `groupRecentChanges(List<ReviewChange> changes)`

Groups [changes] by what changed, sections in screen order and the newest group first within
each section.

### `groupRecentChangesByDay(List<ReviewChange> changes)`

Groups [changes] by the local day each group's newest change was made: days newest first, and
groups newest first within each day.
