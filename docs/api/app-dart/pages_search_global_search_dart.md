# `global_search.dart`

<small>`pages/search/global_search.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/search/global_search.dart)</small>

## class `SearchDropRoute <T> extends PageRoute<T> with OmiEdgeSwipeRoute<T>`

The search panel's route: not opaque, so the dimmed shell stays painted underneath.

### `dispose()`

## class `SearchDropTransition extends StatelessWidget`

The drop itself, separate from the route so tests and the visual audit can pump one frame of it.

### `build(BuildContext context)`

## class `GlobalSearchSource`

Where search reads from. The API source is production; tests and the visual audit pass fakes.

## class `ApiGlobalSearchSource extends GlobalSearchSource`

### `recapsInRange(String query, DateTime start, DateTime end)`

## class `_Results`

## class `_Scope`

A browsed list opened from a tile: a folder, Starred, or the people.

## class `GlobalSearchPage extends StatefulWidget`

## class `_GlobalSearchPageState extends State<GlobalSearchPage>`

### `initState()`

### `dispose()`

### `_loadOverview()`

### `_onChanged(String value)`

### `setState(()`

### `_run()`

### `_pickDate()`

### `_toggleNoiseOnly()`

### `_clearDateFilter()`

### `_remember(String query)`

### `_useRecent(String query)`

### `_openScope(_Scope scope)`

### `_editFolder(String folderId)`

Long-press on a folder tile: rename, recolor or delete it (the folder chips did this before).

### `_closeScope()`

### `_openConversation(ServerConversation conversation)`

### `build(BuildContext context)`

### `_buildBody(BuildContext context)`

### `_buildBrowse(BuildContext context)`

### `_buildResults(BuildContext context)`

### `_buildScope(BuildContext context, _Scope scope)`

## class `_SearchTile extends StatelessWidget`

A browse tile: glyph, count, and a one-word label. No count when the server could not count.

### `build(BuildContext context)`

## class `_SectionLabel extends StatelessWidget`

### `build(BuildContext context)`

## class `_Emoji extends StatelessWidget`

### `build(BuildContext context)`

## class `_Row extends StatelessWidget`

One result row: a leading glyph, a title, and an optional one-line subtitle.

### `build(BuildContext context)`

## Functions

### `_hexColor(String hex)`

### `_memoriesFilterFor(String query, String content)`

What Memories is filtered by when a memory found for [query] is opened.

Memory search finds a memory that holds any one word of the query, but Memories only lists the
memories that hold its whole filter. Keep the whole query when this memory holds it, otherwise
use the longest query word it holds, so the memory that was tapped is in the list.
