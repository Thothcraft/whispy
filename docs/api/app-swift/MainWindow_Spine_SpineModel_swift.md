# `SpineModel.swift`

<small>`MainWindow/Spine/SpineModel.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Spine/SpineModel.swift)</small>

## enum `SpineKind : String, CaseIterable, Identifiable, Sendable`

The one axis the spine filters on.

`everything` is not a fourth kind of row — it is the absence of a filter — which is why
`SpineRow.kind` can never hold it.

## struct `SpineMoment : Identifiable, Equatable, Sendable`

One frame that was on screen.

Deliberately not `Screenshot`: the spine needs seven small fields to lay a row out and decode a
thumbnail, and carrying the full record — OCR text, its bounding-box JSON, an embedding blob —
through a day of thousands of frames is the difference between a scroll and a stall.

It carries exactly the columns `RewindThumbnailLoader` needs to find the pixels, so a strip
never has to go back to the database for a second row per picture.

## struct `SpineMemory : Identifiable, Equatable, Sendable`

One memory, as the spine needs it.

## struct `SpineTask : Identifiable, Equatable`

One task in the chronology, retaining its authoritative task-store value for completion writes.

## struct `SpineMemoryCopy : Equatable, Sendable`

A memory's text, split where it repeats.

Memories are generated, and generated copy runs to a template: four in a row arrive as
"Focused on Omi App: …", "Focused on Omi: …", "Focused on Omi App: …", "Focused on Omi Memories: …".
Set as one sentence in the largest reading role the spine owns, the half that is the *same* every
time is the loudest thing on the surface, and the half that is actually this memory is what the eye
gets to last.

So the repeated half is presented as a quiet label over the sentence rather than as its opening
words. **Nothing is hidden and nothing is truncated:** `label` and `body` together are the whole
text less the colon that already separated them, and a memory with no such prefix keeps its
sentence whole and has no label at all.

## struct `SpineConversation : Identifiable, Equatable`

A conversation plus the two counts the row states about it.

## struct `SpineBrainMap : Equatable, Sendable`

The end-of-day brain-map card's copy.

It is a summary of a day's memories and it is filed under memories — never a destination of its
own. Opening it routes to the surface that owns the graph.

## struct `SpineRow : Identifiable, Equatable`

One row of the spine.

## enum `Content : Equatable`

## enum `SpineDayDateKey`

Formats `SpineDay.id` (local start-of-day) as the backend's `YYYY-MM-DD` key.

Must use the same calendar the day was composed in. A UTC formatter here renders the
previous evening in every zone east of UTC, and every recap lookup misses.

## struct `SpineDay : Identifiable, Equatable`

One day of the spine, with the header that counts it.

## struct `SpineDayCollapse : Equatable`

Which days are folded shut, as a value.

**Keyed by the day's own identity, never by its position.** The spine pages older days in as you
scroll, so a set keyed by index folds a *different* day the moment a page lands — the day you
collapsed reopens and the one above it closes, which reads as the list rearranging itself.

**Session-only, deliberately.** A day found silently collapsed on the next launch is
indistinguishable from a day whose capture failed, and this surface is the one place a user checks
whether Omi recorded anything at all. Folding is a thing you do while reading, not a preference.

### `contains(_ dayID: Date)`

## struct `SpineDayScreen : Equatable, Sendable`

What the spine knows about one day of screen capture.

The exact `total` and the exact `hourCounts` come from every row in the day; `sampled` is the
handful a strip can actually draw. Keeping the count separate from the sample is what lets a
header say 1,204 while the strip shows eight of them.

## enum `SpineComposer`

## enum `SpineFormat`

Every string the spine shows, in one place, so the phrasing is a test rather than a screenshot.
