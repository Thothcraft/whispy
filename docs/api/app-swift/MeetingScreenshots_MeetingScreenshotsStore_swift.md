# `MeetingScreenshotsStore.swift`

<small>`MeetingScreenshots/MeetingScreenshotsStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MeetingScreenshots/MeetingScreenshotsStore.swift)</small>

## enum `MeetingNoteScreenshotsFeature`

The feature gate. Server-controlled per the contract's `meeting_note_screenshots_enabled`
account setting (default true) — this mirrors it into `UserDefaults` so the check stays
synchronous, the same idiom `ChatToolExecutor.isChatScreenshotSharingEnabled` already uses for
the sibling screenshot-sharing grant. Off = the pipeline never runs, so a previously-persisted
set is never fetched and never rendered either ("existing frames stay hidden").

## class `MeetingScreenshotsStore : ObservableObject`

### `load(conversationID: String, selectionWindow: MeetingScreenshotSelectionWindow?)`

### `loadAndWait(conversationID: String, selectionWindow: MeetingScreenshotSelectionWindow)`

### `refreshPersistedSet()`

Re-fetch the persisted set from the server. Used both after a delete — the server may have
promoted another already-persisted frame to banner, and this is how the client finds out,
since it never decides that itself — and to recover from an expired signed URL rather than
leave a broken image on screen (`url_expires_at` is 60 minutes).

### `refreshAfterContentUnavailable()`

A thumbnail failed to load — most often an expired signature. Every visible tile may report at
once, so concurrent reports coalesce into one refetch.

### `deleteFrame(frameID: String)`

Delete one persisted frame. The caller (the lightbox) confirms the destructive action before
this runs. What happens to the banner afterward is the server's call, not this method's — it
only re-reads whatever set comes back.

## enum `Phase : Equatable`
