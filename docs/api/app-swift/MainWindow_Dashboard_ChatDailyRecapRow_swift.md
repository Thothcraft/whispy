# `ChatDailyRecapRow.swift`

<small>`MainWindow/Dashboard/ChatDailyRecapRow.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Dashboard/ChatDailyRecapRow.swift)</small>

## struct `ChatDailyRecapRow : View`

The daily recap, where it belongs in Chat: **in history.**

The transcript renders one of these rows at the day boundary the recap is about — before the
first message on or after the recap's date — so it scrolls with the thread like any other row.
It is a quiet, full-width history marker, not chrome pinned over the viewport: nothing is
inset for it, nothing floats, and it cannot move the live edge, which is why the pinned bar's
admission and inset machinery (INV-CHAT-2's banner constraints) no longer exists in Chat.

**Below the messages in hierarchy, on purpose.** Left-aligned text one step smaller than the
bubble's, a soft fill with no border, and a trailing chevron — a marker in the thread, not
another card. Centered bordered prose reads as an answer; the day boundary is the quieter
thing. A doorway, not the experience: day label, the day's emoji beside a one-line headline,
at most three lines of overview, and the day's stats as a strip of micro chips (the same
numbers the Activity day card shows, at bubble-row weight) — the full record and its actions
live on `DailyRecapPage`, which clicking opens through the typed recap route.

## enum `ChatDailyRecapRowPlacement`

Where the recap row goes, decided once and tested without a view.

The row anchors **above the first message on or after the recap's day** — it is a day boundary
in the thread, so it must sit where that day begins. Two shapes of thread place it
differently, and one renders nothing at all:

- **No message in the loaded window is on or after the recap's day.** The recap is newer than
everything loaded, so it is the newest thing in the thread: the marker takes the live edge,
above the last row. (The row carries its own day label, so it claims nothing about the
messages it sits below.)
- **The boundary is at the very top of the loaded window while older messages exist above
it.** The day may begin further up; anchoring at the first loaded row would put the marker
above messages from the same day whenever more history loads, so it waits.
- **An empty thread** renders nothing — the empty state owns that surface.
