# `ui_guidelines.dart`

<small>`utils/ui_guidelines.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/ui_guidelines.dart)</small>

## class `AppStyles`

Legacy style constants. Superseded by the tokens in `lib/ui/omi_tokens.dart`: use `OmiColors`,
`OmiType`, `OmiRadius` and `OmiSpacing` in new code, and migrate a file off `AppStyles` when you
touch it. The values here are intentionally left as they were so existing screens do not shift.

## class `AppTheme extends ThemeExtension<AppTheme>`

Theme extension to provide app styles as part of the theme

### `lerp(ThemeExtension<AppTheme>? other, double t)`

### `applyToTheme(ThemeData theme)`

Apply AppTheme to ThemeData
