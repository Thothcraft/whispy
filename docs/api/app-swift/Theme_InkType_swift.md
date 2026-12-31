# `InkType.swift`

<small>`Theme/InkType.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Theme/InkType.swift)</small>

## extension `Font`

## extension `InkTextStyle`

The roles again, on the type they produce, so every call site can infer the base:
`.inkStyle(.introHero)` rather than `.inkStyle(InkType.introHero)`. `InkType` stays the place the
values are defined; this is only how they are spelled at the point of use.

## extension `View`

## extension `Text`
