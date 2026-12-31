# `AppBuild.swift`

<small>`AppBuild.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppBuild.swift)</small>

## enum `AppBuild`

## enum `ExternalPreviewBackend : String, Equatable`

## struct `Configuration : Equatable`

Preview bundle identity, the explicit Info.plist marker, and the selected backend are
all evaluated together. The reserved identity is the safety boundary: an artifact with
a preview identity is always restricted, even if a packaging error omits its marker.
