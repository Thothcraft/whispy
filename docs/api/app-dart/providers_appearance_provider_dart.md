# `appearance_provider.dart`

<small>`providers/appearance_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/appearance_provider.dart)</small>

## class `AppearanceProvider extends ChangeNotifier`

Persists the user's appearance choice. Preference initialization preserves
System for existing installs and pins Light for new ones; unknown values use Light.

### `parse(String? value) => switch (value)`

### `setMode(ThemeMode mode)`

## Functions

### `resolveAppearanceBrightness(ThemeMode mode, Brightness systemBrightness) => switch (mode)`
