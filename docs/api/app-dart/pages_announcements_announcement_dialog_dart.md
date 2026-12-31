# `announcement_dialog.dart`

<small>`pages/announcements/announcement_dialog.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/announcements/announcement_dialog.dart)</small>

## enum `AnnouncementOutcome`

How the reader left an announcement or feature screen.

## class `AnnouncementDialog extends StatelessWidget`

A product announcement: optional image, title, body, optional call to action, Not Now and a
trailing close X. The scrim does not dismiss it, so a stray tap never counts as an answer.

### `show(BuildContext context, Announcement announcement)`

Shows the announcement and resolves with how the reader left it.

### `build(BuildContext context)`

### `_openAction(String action)`

## class `AnnouncementRoute extends AnnouncementAction`

## class `AnnouncementUrl extends AnnouncementAction`

## class `_AnnouncementImage extends StatelessWidget`

### `build(BuildContext context)`

## Functions

### `parse(String action)`
