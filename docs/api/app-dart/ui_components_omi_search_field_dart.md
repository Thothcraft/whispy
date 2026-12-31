# `omi_search_field.dart`

<small>`ui/components/omi_search_field.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_search_field.dart)</small>

## class `OmiSearchField extends StatefulWidget`

The one search field: a 48pt [OmiColors.surface1] capsule with a magnifier, the placeholder,
and a clear X that appears once there is text.

The placeholder says what it searches ("Search conversations", "Search memories"), sentence
case, with no trailing ellipsis.

The field owns a controller when none is passed. Clearing empties the text, calls [onChanged]
with `''`, then [onCleared]; keyboard focus is kept so the user can type again.

## class `_OmiSearchFieldState extends State<OmiSearchField>`

### `initState()`

### `didUpdateWidget(OmiSearchField oldWidget)`

### `dispose()`

### `_onTextChanged() => setState(()`

### `_clear()`

### `build(BuildContext context)`
