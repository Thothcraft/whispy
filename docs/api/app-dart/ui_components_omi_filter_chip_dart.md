# `omi_filter_chip.dart`

<small>`ui/components/omi_filter_chip.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_filter_chip.dart)</small>

## class `OmiFilterChip extends StatelessWidget`

One choice in a row of list filters ("All 12", "Needs Voice 3"). Exactly one chip in the row is
[selected]; it is filled with the neutral accent (INV-UI-1), the others sit on
[OmiColors.chipSurface].

[count], when given, is drawn after the label; [semanticsLabel] must then say what it counts
("Needs Voice, 3 people"). [icon], when given, leads the label (the "+" of "Add Person"); with
an empty label the chip is that icon alone, named by [semanticsLabel]. The visual chip is 32pt;
the touch target is 44pt.

### `build(BuildContext context)`

### `_withIcon(Widget text, Color foreground)`
