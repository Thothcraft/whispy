# `SettingsContentView+Controls.swift`

<small>`MainWindow/Pages/Settings/Components/SettingsContentView+Controls.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/Components/SettingsContentView+Controls.swift)</small>

## enum `SettingsControlMetrics`

## struct `SettingsMenuPicker <SelectionValue: Hashable, Content: View>: View`

## extension `View`

### `settingsTextInputStyle()`

## extension `SettingsContentView`

### `voiceSpeedSlider(settingId: String)`

### `notificationFrequencySlider(settingId: String)`

Stepped slider for `notifications.frequency` matching the voice-speed slider
pattern. Six positions: Off / Minimal / Low / Balanced / High / Maximum.
Sits inside the existing Notifications card, so it does not wrap itself in
another `settingsCard` — it just applies the highlight modifier directly.

### `tierPickerRow(tier: Int, label: String, subtitle: String)`

### `statRow(label: String, value: Int)`

### `statRowLoading(label: String)`

### `formatNumber(_ n: Int)`

### `loadAdvancedStats()`

### `loadChatMessageCount()`

### `fontShortcutRow(label: String, keys: String)`

A printed chord in a settings row. The one place a monospaced face appears on this surface, and
it is `SettingsKeyHint` rather than a second spelling of one.

### `settingsCardHeader(icon: String, title: String)`

A card's own heading: the icon in the tile every settings row uses, and the title beside it.

The tile rather than a bare glyph, for the reason `SettingsIconTile` exists — a column of SF
Symbols at wildly different optical weights only lines up on a fixed ground.

### `performStepHaptic()`

### `linkRow(title: String, url: String)`

### `trackingItem(_ text: String)`

### `privacyBullet(_ text: String)`

## Functions

### `body(content: Content)`
