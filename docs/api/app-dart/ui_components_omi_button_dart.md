# `omi_button.dart`

<small>`ui/components/omi_button.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_button.dart)</small>

## enum `OmiButtonVariant`

What a button does, which decides how loud it is.

## enum `OmiButtonSize`

Button heights. Both keep a touch target of at least 44pt.

## class `OmiButtonColors`

## class `OmiButton extends StatefulWidget`

The app's text button.

```dart
OmiButton(label: l10n.save, onPressed: _save)                       // primary, 48pt
OmiButton.secondary(label: l10n.tryAgain, onPressed: _retry, size: OmiButtonSize.compact)
OmiButton.destructive(label: l10n.deleteAccount, onPressed: _confirmDelete, expand: true)
OmiButton.tertiary(label: l10n.skip, onPressed: _skip)
```

When [onPressed] returns a [Future], the button shows a spinner and ignores taps until it
completes — also when it throws: the error is reported through [reportOnPressedError] and
the button becomes tappable again. Pass [isLoading] to drive the spinner from outside.
A handler that must not spin for the whole future (a confirm dialog in front of the button)
should stay synchronous and report detached failures with [reportOnPressedError].
A null [onPressed] disables the button.

Labels are Title Case verbs ("Save", "Try Again", "Delete Conversation").

## class `_OmiButtonState extends State<OmiButton>`

### `_handlePressed()`

### `_report(Object error, StackTrace stack)`

### `build(BuildContext context)`
