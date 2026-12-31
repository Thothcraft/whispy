# `conversation_screenshots_section.dart`

<small>`pages/conversation_detail/widgets/conversation_screenshots_section.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/conversation_screenshots_section.dart)</small>

## class `ConversationScreenshotsSection extends StatefulWidget`

"What was on screen": the meeting's approved screenshots as a horizontal strip in the summary,
the mobile twin of the Mac's `MeetingNoteScreenshotStrip` and web's `ConversationDetailPanel`.

Mobile has no header banner, so the banner frame leads the strip. The section is absent — not
an error card, not an empty state — when the set is empty, when the fetch fails, and when the
account's `meeting_note_screenshots_enabled` setting is off (the server answers that case with
an empty set). A meeting without screenshots is the normal case.

Signed URLs live 60 minutes. The set is re-fetched shortly before they expire while the note is
open, before opening the viewer on a stale set, and once when a thumbnail fails after its
expiry — never by retrying a dead URL.

## class `_ConversationScreenshotsSectionState extends State<ConversationScreenshotsSection>`

### `initState()`

### `dispose()`

### `_load()`

### `_fetch()`

### `_adopt(ConversationScreenshots? set)`

### `_ensureFresh()`

### `_onThumbnailFailed()`

### `_contentBytes(String frameId)`

### `_open(ConversationScreenshot tapped)`

### `_showMenu(ConversationScreenshot frame)`

### `_confirmDelete(ConversationScreenshot frame)`

### `build(BuildContext context)`

## class `_ScreenshotTile extends StatelessWidget`

### `build(BuildContext context)`

## Functions

### `_downloadBytes(String url)`

How the viewer and share sheet fetch a full-size frame. The URL is pre-signed; it carries no
Omi credentials, so it goes out without the app's auth headers.
