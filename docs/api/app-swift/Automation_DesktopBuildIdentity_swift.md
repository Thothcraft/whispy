# `DesktopBuildIdentity.swift`

<small>`Automation/DesktopBuildIdentity.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Automation/DesktopBuildIdentity.swift)</small>

## struct `DesktopBuildIdentity : Codable, Equatable, Sendable`

Source identity embedded into a desktop bundle by `run.sh`.

The fields are treated as one receipt: partial or malformed metadata never
becomes trusted evidence. Older bundles therefore report `unknown` instead
of borrowing the identity of whichever checkout happens to inspect them.

## enum `WorkingTreeState : String, Codable, Sendable`

## struct `DesktopAutomationHealth : Codable`

Unauthenticated identity payload returned by `GET /health`.
