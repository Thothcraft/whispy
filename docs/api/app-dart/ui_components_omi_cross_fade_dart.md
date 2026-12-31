# `omi_cross_fade.dart`

<small>`ui/components/omi_cross_fade.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_cross_fade.dart)</small>

## class `OmiCrossFade extends StatefulWidget`

Fades the old child out and the new one in when [child]'s key or type changes. At rest it is
just [child]: no opacity layer, no stack, no clip, unlike [AnimatedSwitcher], which keeps a
fade layer on every row of a list. Under Reduce Motion the change is instant.

## class `_OmiCrossFadeState extends State<OmiCrossFade> with SingleTickerProviderStateMixin`

### `didUpdateWidget(OmiCrossFade oldWidget)`

### `dispose()`

### `build(BuildContext context)`
