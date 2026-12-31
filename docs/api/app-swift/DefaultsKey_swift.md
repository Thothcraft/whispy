# `DefaultsKey.swift`

<small>`DefaultsKey.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/DefaultsKey.swift)</small>

## enum `DefaultsKey : String`

Compile-checked `UserDefaults` keys (S-13, BL-004 partial).

The defect: `UserDefaults` keys were raw inline string literals scattered
across the app — `"auth_userId"` alone appeared inline ~18 times. A single
typo (`"auth_userld"`) silently reads `nil` with no error, so auth /
onboarding state fails to restore and the failure is invisible.

Routing keys through this enum turns a typo from a silent `nil` into a
compile error, and gives the app one source of truth for each key's string.

This is the auth slice of the migration. New keys should be added here and
read/written through the typed `UserDefaults` accessors below rather than as
inline literals. The SwiftLint `omi_inline_userdefaults_key` custom rule
(in `Desktop/.swiftlint.yml`) is a CI gate that prevents new raw inline
`forKey:` string literals from being introduced elsewhere (the baseline
may only shrink).

## struct `ScopedDefaultsKey`

Compile-checked owner-scoped defaults keys whose final storage key is
derived at runtime.

## extension `UserDefaults`

Typed accessors that take a `DefaultsKey` instead of a `String`.

Each forwards to the stdlib `String`-keyed method via `key.rawValue`, so
overload resolution picks the stdlib method (no recursion). Call sites read
as `UserDefaults.standard.string(forKey: .authUserId)` — the key is now
compiler-checked.

### `string(forKey key: DefaultsKey)`

### `data(forKey key: DefaultsKey)`

### `bool(forKey key: DefaultsKey)`

### `integer(forKey key: DefaultsKey)`

### `double(forKey key: DefaultsKey)`

### `array(forKey key: ScopedDefaultsKey)`

### `stringArray(forKey key: ScopedDefaultsKey)`

### `dictionary(forKey key: ScopedDefaultsKey)`

### `object(forKey key: ScopedDefaultsKey)`

### `removeObject(forKey key: DefaultsKey)`
