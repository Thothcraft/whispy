# `needs_attention_section.dart`

<small>`pages/activity/needs_attention_section.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/activity/needs_attention_section.dart)</small>

## class `NeedsAttentionSection extends StatelessWidget`

Work that could not finish, at the top of Activity: conversations the server gave up summarizing
(with Try Again) and recordings that could not be processed (opening Offline Sync, which owns
their retry). Home never shows these; the bell's warning dot points here.

Capture problems live here too, read from the capture wedge monitor: a pendant that stopped
sending audio (Home has no banner, so the bell's dot points here), a full phone disk pausing
recordings, an upload stalled long enough to need attention, and a sync pipeline silent for a
full day (the watchdog's stall, the one the local notification also speaks for, #15501). The
storage, upload and sync-stall rows open Offline Sync, which owns storage management and retry;
the link row reconnects in place.

### `build(BuildContext context)`

### `_openConversation(BuildContext context, String conversationId)`

## class `_FailedConversationRow extends StatefulWidget`

These failures are read projections, so retry uses the existing fenced
conversation reprocess endpoint. Ledger-backed failures retain keyed retries.

## class `_FailedConversationRowState extends State<_FailedConversationRow>`

### `_retry()`

### `build(BuildContext context)`

### `_row(BuildContext context)`

## class `_AttentionRow extends StatelessWidget`

### `build(BuildContext context)`

### `_row(BuildContext context)`

## class `_CaptureAttentionRow extends StatelessWidget`

A capture problem row, drawn like the summary-failure rows above (settings style, no button):
a neutral badge whose amber glyph names the problem (a link, a disk, an upload), the title says
what is wrong, and a chevron says the row opens Offline Sync. The one exception is an in-place
fix ([actionLabel]): the trailing slot names it in plain text, since a chevron would promise a
page that does not open.

### `build(BuildContext context)`
