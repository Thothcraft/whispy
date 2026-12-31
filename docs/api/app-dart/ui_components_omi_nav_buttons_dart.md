# `omi_nav_buttons.dart`

<small>`ui/components/omi_nav_buttons.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_nav_buttons.dart)</small>

## class `OmiBackButton extends StatelessWidget`

The leading control of every pushed page.

Rule: a page that **replaced** the one you were on (a push) leaves by [OmiBackButton] on the
leading edge; a surface that **floats over** it (sheet, full-screen modal, viewer) leaves by
`OmiCloseButton` on the trailing edge. Never an X on a push, never a chevron on a modal.

The glyph is the platform's back icon ([BackButtonIcon]: the iOS chevron on Apple platforms,
the Material arrow on Android), the label is the localized "Back", and the target is 44pt.
Pressing it calls [onPressed], or `Navigator.maybePop` when that is null — so it behaves like
the edge swipe and the Android system back.

```dart
Scaffold(appBar: AppBar(leading: const OmiBackButton(), title: Text(l10n.dataPrivacy)))
```

Use [OmiBackButton.circled] when the header floats over content (conversation detail, app
detail): same glyph, drawn in a 36pt circle.

### `build(BuildContext context)`

## class `OmiCloseButton extends StatelessWidget`

The trailing X of a modal surface: bottom sheets, full-screen dialogs, media viewers.

Localized "Close" label, 44pt target, `Navigator.maybePop` by default. See [OmiBackButton] for
the push/modal rule. [OmiCloseButton.circled] draws it in a 36pt circle for headers that float
over content (viewers).

### `build(BuildContext context)`
