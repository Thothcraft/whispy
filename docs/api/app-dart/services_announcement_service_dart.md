# `announcement_service.dart`

<small>`services/announcement_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/announcement_service.dart)</small>

## class `AnnouncementService`

Service that handles announcement detection and display.
Call this on app startup and after firmware updates.

Every announcement, feature screen and changelog is presented through [PromptQueue]: one at a
time, never while the reader is recording, on a call or updating firmware
(docs/ux-contract.md §14). An announcement is marked seen on the server only when the reader
answers it — its call to action, its close X or "Got It" — never on Not Now, system back or a
stray tap.

### `_queuePendingAnnouncements(AnnouncementProvider provider, int priority)`

Queues every pending announcement (the backend already sorts them by priority).
Changelogs are handled separately via getAppChangelogs().

### `_present(BuildContext context, AnnouncementProvider provider, Announcement announcement)`
