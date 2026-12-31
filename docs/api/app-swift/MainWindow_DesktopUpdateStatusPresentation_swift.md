# `DesktopUpdateStatusPresentation.swift`

<small>`MainWindow/DesktopUpdateStatusPresentation.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/DesktopUpdateStatusPresentation.swift)</small>

## enum `DesktopUpdateStatusPresentation`

Pure status mapping for Sparkle update UI shared by the chat-first top bar,
Settings → About, and the legacy sidebar widget (#11108).

## enum `Kind : Equatable`

## struct `DesktopUpdateStatusProgressIndicator : View`

Compact spinner for update chrome. macOS `ProgressView()` defaults to a
linear bar (~100pt+), which left a blank gap beside "Downloading…" in the
top-bar chip; pin circular style and a caption-sized frame.

## struct `DesktopUpdateStatusChipLabel : View`

Production label for `DesktopUpdateStatusChip`, extracted so layout tests
can measure the hugging width without Sparkle session state.

## struct `DesktopUpdateStatusChip : View`

Compact chip shown in `DesktopTopBar` so chat-first shell users see Sparkle
progress (the legacy sidebar widget it used to share this job with is gone).

## struct `DesktopUpdateStatusBanner : View`

Expanded accent card used by the legacy sidebar (and any future full-width surface).
