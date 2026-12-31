# `language_selection_dialog.dart`

<small>`pages/settings/language_selection_dialog.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/language_selection_dialog.dart)</small>

## class `LanguageSelectionDialog`

Asks for the primary language (the one language setting; docs/ux-contract.md §12).

A searchable list in the shared sheet. It always closes (X, swipe, scrim tap): a user with no
saved language keeps the default and is asked again next session, never held on a sheet whose
save may not succeed (a backend fence, no network).

## class `_PrimaryLanguagePicker extends StatefulWidget`

## class `_PrimaryLanguagePickerState extends State<_PrimaryLanguagePicker>`

### `initState()`

### `dispose()`

### `_scrollToSelected()`

### `_filter(String query)`

### `setState(()`

### `_save()`

### `build(BuildContext context)`
