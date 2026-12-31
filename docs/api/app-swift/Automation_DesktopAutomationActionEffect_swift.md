# `DesktopAutomationActionEffect.swift`

<small>`Automation/DesktopAutomationActionEffect.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Automation/DesktopAutomationActionEffect.swift)</small>

## enum `DesktopAutomationActionEffect : String, Codable, CaseIterable, Sendable`

Effects an automation action may have, including work it starts asynchronously.
Registration must declare the union of all supported parameter paths. An empty
set means a read-only observation; a name containing `probe` proves nothing.
Incidental diagnostic logging/analytics is outside this product-effect contract.
