# `DailyRecapPage.swift`

<small>`MainWindow/Dashboard/DailyRecapPage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Dashboard/DailyRecapPage.swift)</small>

## struct `DailyRecapPage : View`

The day's recap, whole: the headline, the overview, the stats, and every section with its
conversation links and its actions — a full-page destination, not a sheet and not a banner.

It is hosted by the Chat-first shell on the glass page lane like the other full pages, opened
from the two surfaces that show a recap (the Chat transcript's in-history row and the Activity
day). The route carries identity only (`DailyRecapRouteRef`), so this page re-reads the record:
shared store first, then the API by id. A relaunch onto the persisted route re-fetches, and a
record that has since disappeared degrades to an honest "gone" state instead of stale text.
