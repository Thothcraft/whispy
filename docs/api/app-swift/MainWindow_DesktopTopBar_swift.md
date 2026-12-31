# `DesktopTopBar.swift`

<small>`MainWindow/DesktopTopBar.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/DesktopTopBar.swift)</small>

## struct `DesktopTopBar : View`

The constant floating top bar.

**It carries the destinations flat, and nothing opens.** On the left, one pill per destination:
`Chat`, `Brain`, `Tasks`, `Apps`. On the right, operational status and Settings
stay persistent; referral remains available from Settings without competing
with the product's primary destinations.

The bar used to spell out `Home · Memory · Tasks · Apps` beside `Listening` and `Capture`, and both
halves were wrong once Home became a search surface. A **`Memory` destination sitting next to a
field that already returns memories is a contradiction** — the user reads it as two different
memories — so the destinations that search absorbs are reached through `Activity`, which is where
the whole corpus lives when you want to browse it rather than ask for it. The right-hand pills,
meanwhile, were two labels permanently occupying the corner of a window whose point is the field in
the middle of it; `ShellStatusIcons` carries the same state in a dot and the same sentence in a
tooltip, at a third of the width.

That pill — then labelled `Library` — briefly opened a **hover menu** of seven destinations, and
that was the worse mistake: a control that opens because the pointer crossed it and closes because
the pointer left on the way to the row you wanted. It is gone. Three of its seven entries were the
Memory hub's own views and now live as chips on the page this pill opens
(`ActivityDestinationChip`); the rest are the flat pills above. See
`TopNavigationDestinations.swift` for the full argument and `ShellDestination` for the
reachability contract that keeps it honest.

**Nothing became unreachable.** INV-NAV-1 is about the destination a shell routes to, not about how
many pills the bar has: every established destination — Home, Conversations, Memories, Brain Map,
Tasks — still lands on its own feature-complete page. `Insights` is not in that list
because its page was deleted rather than rehoused: the invariant forbids *stranding* a destination
behind a reduced copy, not retiring one. What the assistant produces still arrives, as memories and
notifications, and Home's knows-list still reads its history (`InsightStorage`).

**It is a panel, and it is the same panel as the two below it.** The window has no ground
(`ShellWindowChrome`), so a bar drawn with nothing behind it is type hanging on the user's wallpaper
— legible, and reading as a fault rather than as a design. One full-lane bar rather than a pill
hugging its own content, for two reasons: the row already pins its trailing controls to the lane's
trailing edge, so a content-hugging shape would have to become *two* pills and lose that edge; and
three objects stacked on one lane with one corner and one shadow read as one surface, where a narrow
pill floating over two wide panels reads as a stray. Everything it wears is `InkGlass`'s.

## struct `TopNavigationTrailingControlsLayout <UpdateStatus: View, StatusControls: View>: View`

The right-side controls in their visual order. These are persistent because
they report live app state; promotional actions live in Settings instead.

## enum `TopNavigationLayoutMetrics`
