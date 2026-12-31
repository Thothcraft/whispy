# `chat_composer_parts.dart`

<small>`pages/chat/widgets/chat_composer_parts.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/chat_composer_parts.dart)</small>

## class `ChatComposerSideButton extends StatelessWidget`

The quiet round button at the composer card's leading edge: Attach (idle) or Discard (recording),
a 36 pt circle in a 44 pt target.

Labelled for screen readers and long-press; [onPressed] null draws it disabled.

### `build(BuildContext context)`

## class `ChatAppChip extends StatelessWidget`

Who answers: Omi or the chat app picked for this thread, as a small chip in the composer.
Tapping it opens the chat apps drawer.

### `build(BuildContext context)`

## class `ChatComposerRoundButton extends StatelessWidget`

The round 38 pt button at the composer card's trailing edge (mic, send), in a 44 pt target.

A disabled button is visibly disabled: a dark fill and a dimmed glyph instead of the white
"ready" fill. The glyph is a widget (FontAwesome `arrowUp` / `microphone`, like the side
button's `plus`), 16 pt and tinted through [IconTheme].

### `build(BuildContext context)`

## class `ChatSelectedFilesStrip extends StatelessWidget`

Thumbnails of the files picked for the next message, each with a labelled remove control and
a spinner while it uploads.

### `build(BuildContext context)`

### `DecorationImage(image: FileImage(preview), fit: BoxFit.cover, onError: (_, __)`

## class `_RemoveFileButton extends StatelessWidget`

### `build(BuildContext context)`
