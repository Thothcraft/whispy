# `app_form_fields.dart`

<small>`pages/apps/widgets/app_form_fields.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/apps/widgets/app_form_fields.dart)</small>

## class `AppFormCard extends StatelessWidget`

A grouped section of an app form: a [OmiColors.surface1] card with large corners.

### `build(BuildContext context)`

## class `AppFormSectionTitle extends StatelessWidget`

A section title inside an [AppFormCard]; [isRequired] appends a red asterisk.

### `build(BuildContext context)`

## class `AppFormDocsButton extends StatelessWidget`

The question-mark control next to a section title that opens the developer docs.

### `build(BuildContext context)`

## class `AppFormSelectorField extends StatelessWidget`

A read-only field that opens a picker: the chosen [value] (or the [placeholder]) and a chevron.

### `build(BuildContext context)`

## class `AppFormOption <T>`

One choice in [showAppOptionPicker].

## class `AppScreenshotsSection extends StatelessWidget`

The "Preview screenshots" card of the app forms: a horizontal strip of 2:3 thumbnails, each
opening the viewer and carrying a remove control, and an add tile at the end.

With [collapseWhenEmpty] the card shows only its title and an add control until the first
screenshot is added (the submit form); otherwise the add tile is always in the strip.

### `build(BuildContext context)`

### `_addTile(BuildContext context)`

### `_thumbnail(BuildContext context, int index)`

## class `AppSourceCodeUrlSection extends StatelessWidget`

The "GitHub Repository URL" card of the app forms (required for external integrations and
proactive notifications).

### `build(BuildContext context)`

## Functions

### `pick()`

### `openAppScreenshots(BuildContext context, List<String> urls, int initialIndex)`

Opens an app's screenshots full screen, as a modal with a close X.
