# `omi_tokens.dart`

<small>`ui/omi_tokens.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/omi_tokens.dart)</small>

## class `OmiPalette`

## class `OmiMotion`

Animation durations and curves that honour the system's Reduce Motion setting.

Read durations through [OmiMotion.of] so that `MediaQuery.disableAnimations` (iOS Reduce
Motion, Android "Remove animations") turns them into [Duration.zero]:

```dart
AnimatedOpacity(duration: OmiMotion.of(context).standard, curve: OmiMotion.standardCurve, ...)
```

### `of(BuildContext context)`

The durations for this context: all [Duration.zero] when the user asked the system to remove
animations.
