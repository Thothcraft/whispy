# `SettingsContentView+DeveloperKeys.swift`

<small>`MainWindow/Pages/Settings/Sections/SettingsContentView+DeveloperKeys.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/Sections/SettingsContentView+DeveloperKeys.swift)</small>

## enum `BYOKReconciliation`

What a settled BYOK key set owes the backend.

The key fields are `SecureField`s bound straight to `@AppStorage`, so the
binding is written on *every character*. Reconciling on each of those writes
pinged provider auth endpoints with a half-typed key and flapped the
backend free-plan flag once per keystroke. Deciding the action from the
settled key set — separately from performing it — is what makes that policy
testable without a network.

## enum `Action : Equatable`

## extension `SettingsContentView`

### `migrateLegacyBYOKSelection()`

### `byokWarningCard(_ text: String, settingId: String)`

### `clearAllBYOKKeys()`

### `refreshBYOKActivation()`

### `byokStatusBadge(_ status: BYOKValidator.Status)`
