# `omi_settings.dart`

<small>`ui/components/omi_settings.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_settings.dart)</small>

## class `OmiSwitch extends StatelessWidget`

The on/off control for a setting. Neutral colours (INV-UI-1): on uses the palette accent.

Adaptive: a [CupertinoSwitch] on Apple platforms (inverse accent thumb), a Material
[Switch] elsewhere (styled by the app theme). Checkboxes are only for picking items out of a
list, never for a setting. Platform switches give their own haptic feedback.

Inside a settings row use `OmiSettingsRow.toggle`, which makes the whole row the target.

### `build(BuildContext context)`

## class `OmiSectionHeader extends StatelessWidget`

A section title above a group of rows or cards: 20pt semibold, optional supporting line and a
trailing control (e.g. a compact "Add" button).

### `build(BuildContext context)`

## class `OmiSettingsGroup extends StatelessWidget`

A rounded [OmiColors.surface1] card holding [OmiSettingsRow]s, separated by hairlines.

```dart
OmiSettingsGroup(
header: l10n.account,
children: [
OmiSettingsRow(leading: const Icon(Icons.person), title: l10n.name, value: name, onTap: _editName),
OmiSettingsRow.toggle(title: l10n.autoSync, value: autoSync, onChanged: _setAutoSync),
],
)
```

### `build(BuildContext context)`

## class `OmiSettingsRow extends StatelessWidget`

One settings row: leading icon, title, optional subtitle, and one trailing element — a chevron
(navigates), a switch ([OmiSettingsRow.toggle]), a value text, or a custom widget.

The whole row is the touch target (at least 48pt tall) and one accessibility node. A row with
[onTap] and no other trailing element shows a chevron.

Place rows in an [OmiSettingsGroup]; a lone row paints no background of its own.

### `build(BuildContext context)`
