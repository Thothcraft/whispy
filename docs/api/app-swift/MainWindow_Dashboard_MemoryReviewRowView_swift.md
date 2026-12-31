# `MemoryReviewRowView.swift`

<small>`MainWindow/Dashboard/MemoryReviewRowView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Dashboard/MemoryReviewRowView.swift)</small>

## struct `MemoryReviewSection : View`

"Things I learned today" — the memories the day produced, each one correctable.

The section is the whole point of the contract behind it. A summary that only *tells* the owner
what Omi thinks it learned is a claim they cannot answer; three rows with ✓ / ✗ / Fix make the
claim answerable, and every answer is a real mutation on the memory it names. Rejection is not
cosmetic — it feeds bounded negative feedback back into extraction — so the copy under a dropped
row is true rather than reassuring.

Empty renders nothing at all: no header, no frame, no "nothing yet". A quiet day is not a
broken card.

## struct `MemoryReviewRowView : View`

One memory, one verdict.

The row never owns the verdict: it draws `model.displayed`, which is the memory's own state with
an optimistic override held only while a request is in flight. A failed request clears the
override and says so inline; nothing is written to defaults, and nothing about the vote lives in
the chat row.
