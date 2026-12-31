# `HomeAskBarControls.swift`

<small>`MainWindow/Pages/HomeAskBarControls.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/HomeAskBarControls.swift)</small>

## enum `HomeAskBarPrimaryAction : Equatable`

What the Home ask bar puts in its trailing slot, as a decision rather than a
chain of `if`s inside the view.

Home's ask bar is the app's primary composer, and it shipped without two of
the three controls the other composers carry: there was no microphone at all,
and Send existed only once you had already typed. Everything before the first
keystroke — the state a composer spends most of its life in — rendered as a
paperclip and a Connect chip, which is a chat box with no visible way to chat.

Stating it as a value is what makes "Send is always on screen" testable
without a screenshot: the old rule had a fourth branch that resolved to
`EmptyView()`, and an empty branch is invisible to every check except the eye.

## struct `HomeAskBarControls : Equatable`

The Home ask bar's trailing cluster, resolved from composer state.

## struct `HomeAskBarTrailingControls : View`

The Home ask bar's trailing controls: Connect while the bar is at rest, then
the primary Send / Stop disc.

The microphone is deliberately *not* here — it joins the leading cluster next
to the paperclip, which is where `ChatInputView` already puts it. Both live in
the main window and should read as one control vocabulary; the floating bar's
composer has no leading cluster to join, so its mic sits beside Send instead.

## struct `HomeAskBarConnectButton : View`
