# `live_conversation_refresher.dart`

<small>`pages/conversation_detail/live_conversation_refresher.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/live_conversation_refresher.dart)</small>

## class `LiveConversationRefresher`

Re-reads the open conversation every [every] while it is still going or its transcript is still
arriving (tile state live or transcribing), so its transcript stays current and the page sees it
move on to writing its summary. The detail page owns it, so it runs whichever tab is selected: a
live conversation opens on Transcript, where the Summary tab is not built. One read at a time, and
none while another route covers the page.

### `awaitsSummary(ServerConversation? conversation)`

Whether [conversation] has not reached its summary yet: still going, or its transcript still arriving.

### `_tick()`

### `dispose()`
