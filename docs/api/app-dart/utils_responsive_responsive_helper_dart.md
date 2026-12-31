# `responsive_helper.dart`

<small>`utils/responsive/responsive_helper.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/responsive/responsive_helper.dart)</small>

## class `ResponsiveHelper`

Legacy responsive helper and colour palette. Its palette conflicts with the app's tokens and its
accents break INV-UI-1; new code uses `OmiColors` and the other tokens in
`lib/ui/omi_tokens.dart`, and files migrate off this class when touched. Its scaling helpers are
tuned for a desktop-width layout and shrink phone text; do not use them on mobile screens.

### `ResponsiveHelper(this.context)`
