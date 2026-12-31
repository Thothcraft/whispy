# `episode_provider.dart`

<small>`providers/episode_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/episode_provider.dart)</small>

## class `EpisodeProvider extends ChangeNotifier`

The server's episodes overlay, as the app shows it: the live episode (Home's first row and the
live episode page) and the episode a finished conversation belongs to (its Moments section).

[enabled] is the server capability. It starts false and stays false on a 404 or an
`enabled: false` answer, so an older or switched-off server keeps today's per-conversation UI.

### `observeHomeConversations(ConversationProvider provider)`

Retain the local delete fence after the conversation provider retires its in-flight
tombstone. An older episode snapshot must not resurrect that member. Undo/failure
restores it to the conversation list, which releases this projection-only fence.

### `_syncHomeVisibility()`

### `invalidateHome()`

### `_closedOnHome(String episodeId)`

### `_holdHome(DateTime from, DateTime to, String key, int generation)`

Nothing else rebuilds Home while a finished episode waits, so re-read until it settles.
Budgets survive settlement, new episodes, invalidation and range revisits. Each timer can
fetch only the remaining budget: at most 10 backend calls per held episode in total and
20 per user/window over this provider's lifetime, plus ordinary explicit Home loads.
One initial P-page load plus all automatic retries costs at most P + 20 calls.

### `_homeHeldByProcessingMember(Episode episode)`

A closed episode needs another read while a member is still processing: Home's pending hold
keeps the uncomposed copy on screen until a read brings the composed one.

### `debugSetHomeEpisodes(List<Episode> episodes)`

### `_ensureOwner()`

### `_remember(Episode episode)`

### `_savePointer(String name, Episode episode)`

### `recoverPrevious([String? conversationId])`

### `_recoverFromPointers()`

### `refreshLive()`

Re-reads the live episode. A failed read keeps what was shown; a 404 means no episodes here.

### `_reschedule()`

### `episodeFor(String conversationId)`

The episode [conversationId] belongs to. Coalesce reads and keep only a short-lived cache:
finalization can add moments even after the episode closes and another one starts.

### `_clock().difference(cachedAt) < episodeCacheTtl)`

### `openEpisode(String episodeId)`

One read per open, with at most eight more reads only while the server says
notes are deferred. Concurrent opens coalesce; leaving the page cancels polling.

### `cancelOpenEpisode(String episodeId)`

### `_readOpened(String episodeId, Object token)`

### `_mergeOpened(Episode episode)`

### `watch()`

Starts polling while at least one live surface is on screen.

### `unwatch()`

### `onLiveFinalized()`

The person ended the live conversation (Wrap up, a pendant double-tap, Finish): the live
episode closes at once and the next one counts from now. The ended conversation shows as a
processing row; its notes and items still reach the closed episode on the server.

### `dismissItem(String itemId)`

Undo on a captured item: hidden at once, dismissed on the server; restored if that fails.

### `dispose()`
