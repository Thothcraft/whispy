# `ShellPageKeyboardTarget.swift`

<small>`MainWindow/ShellPageKeyboardTarget.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ShellPageKeyboardTarget.swift)</small>

## extension `View`

### `shellPageKeyboardTarget(_ focus: FocusState<Bool>.Binding)`

Makes this view the page's keyboard target: focusable, bound to the page's focus state, and
drawing no system focus effect.

For containers at page or content-area scale — the ones whose `onKeyPress` / `onScrollWheel`
handlers need to fire wherever the pointer is. A real control should keep its focus effect;
that is what tells a keyboard user where they are.

`focusEffectDisabled()` is an environment value, so it reaches this subtree. That is the
intended scope here: the shell's pages style their own controls (`.buttonStyle(.plain)`,
`.textFieldStyle(.plain)`) and carry their own hover and selection treatments, so there is no
system-drawn ring underneath to lose. A descendant that genuinely wants one asks with
`focusEffectDisabled(false)`.
