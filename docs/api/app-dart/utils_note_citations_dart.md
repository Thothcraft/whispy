# `note_citations.dart`

<small>`utils/note_citations.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/note_citations.dart)</small>

## class `_KnownIDs`

Keep the transcript iterable lazy until a bracket/link needs exact membership.
Plain titles only materialize IDs actually present in the text for the bare-ID
removal pass; they do not allocate and sort the entire transcript's ID set.

## Functions

### `_keyDigits(int index)`

### `protect(String value)`

### `remove([List<String> ids = const []])`

### `unit(String value)`

### `restore(String value) => value.replaceAllMapped(keyPattern, (match)`

### `_titleBracketGroups(String input)`

Balanced bracket groups that are not inside another closed group.

### `flush()`

### `_isTitleCitation(String content, _KnownIDs known)`

### `_slotDigits(int index)`

### `presentableNoteTitle(String text, Iterable<String> knownIDs)`

Read-time repair of a conversation title (web `presentableNoteTitle`). Titles keep ordinary
bracketed words ("Project [Q3]"): only bracket units made of known IDs, citation-shaped IDs or a
speaker label are debris, and a nested group ("[Project [s01234]]") is kept whole. Everything else
the note repair does applies as for any note text.
