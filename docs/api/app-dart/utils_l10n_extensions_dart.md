# `l10n_extensions.dart`

<small>`utils/l10n_extensions.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/l10n_extensions.dart)</small>

## extension `LocalizationExtension on BuildContext`

Extension on BuildContext for convenient access to localized strings.

Usage:
```dart
Text(context.l10n.deleteConversationTitle)
```

This is cleaner than:
```dart
Text(AppLocalizations.of(context)!.deleteConversationTitle)
```
