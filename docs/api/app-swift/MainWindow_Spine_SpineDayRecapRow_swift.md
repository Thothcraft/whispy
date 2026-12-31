# `SpineDayRecapRow.swift`

<small>`MainWindow/Spine/SpineDayRecapRow.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Spine/SpineDayRecapRow.swift)</small>

## enum `SpineDayRecapContent : Equatable`

What the day's recap slot shows. The recap is chrome for the day, not a `SpineRow`, so it
cannot inflate `memoryCount` / `matchCount` / `subtitle`.

## extension `SpineDayRecapContent`

## struct `SpineDayRecapRow : View`

Recap chrome drawn inside a day's `Section` content, before its rows, so it folds and unfolds
with the day.

A stored recap renders as a **pill: title and summary, nothing else.** The stat chips, the
"Ask about this day" / "Regenerate" buttons, and the highlight chips are gone from the list on
purpose — the day header is the recap's toggle (thin when the day is folded, title + summary
when it is open), and the full experience with badges and actions is `DailyRecapPage`, which
clicking the pill opens as a sheet. The generate affordance for a day with *no* recap stays:
it is not recap chrome, it is the one way to make the recap exist.
