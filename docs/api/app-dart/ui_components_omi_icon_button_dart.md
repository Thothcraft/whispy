# `omi_icon_button.dart`

<small>`ui/components/omi_icon_button.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_icon_button.dart)</small>

## class `OmiIconButton extends StatelessWidget`

An icon-only control. The [label] is required: it is the tooltip on long-press and the name a
screen reader announces. An icon without words is only a control for people who already know
what it does.

The touch target is always [kOmiMinTapTarget] square, whatever the glyph or circle size.

```dart
OmiIconButton(icon: const Icon(Icons.share), label: l10n.share, onPressed: _share)
OmiIconButton.filled(icon: const Icon(Icons.settings, size: 16), label: l10n.settings, onPressed: _open)
OmiIconButton(icon: const Icon(Icons.delete_outline), label: l10n.delete, onPressed: _delete, isDestructive: true)
```

Use [OmiIconButton.filled] for header controls that float over content or sit in the tab-root
headers (a [diameter] circle in [OmiColors.surface1]); the plain style for toolbar and row
actions. For leaving a page or a modal use `OmiBackButton` / `OmiCloseButton`, not this.

### `build(BuildContext context)`
