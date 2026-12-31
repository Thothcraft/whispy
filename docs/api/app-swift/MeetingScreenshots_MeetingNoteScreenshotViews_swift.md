# `MeetingNoteScreenshotViews.swift`

<small>`MeetingScreenshots/MeetingNoteScreenshotViews.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MeetingScreenshots/MeetingNoteScreenshotViews.swift)</small>

## struct `MeetingNoteScreenshotsLayout <BeforeScreenshots: View, AfterScreenshots: View>: View`

The summary body, with the strip in its place among the note's other sections.

The store is passed in rather than created here: the note's header paints this conversation's
banner as its ground, and the header is this view's *sibling* — so one owner above both is the
only arrangement in which the two halves cannot disagree about which frame the banner is.
`ConversationDetailView` still renders its ordinary summary directly when the gate is off, so a
build with the setting disabled constructs no child view and starts no task.

## struct `MeetingNoteHeaderBanner : View`

This conversation's banner ground, painted behind `ConversationDetailView`'s header.

Background only — it draws no text and no picture. The title, date, emoji, back chip and every
action button are the header's own real chrome, in front of it; the frame itself is
`MeetingNoteHeaderInset`, a discrete element in the header's own layout.

**Those are two views because one of them could not be both.** The first attempt put the frame
*in* this ground, behind the chrome, and the two requirements it had to satisfy are mutually
exclusive: the shell is light-pinned (`InkGlass.appearance` is `.aqua`, so `Ink.primary` is
near-black in every window) and approved frames are routinely near-black too, because most of
them are dark-mode editors — so the veil that keeps the title and the five action buttons
legible over a black screenshot is, necessarily, a veil that erases the screenshot. Measured on
a real note, at the strength the header needs it reads as a plain grey gradient and nothing
else. A picture with chrome on top of it is not a picture. So the ground is a wash, and the
frame gets a place of its own where nothing is written over it.

## struct `MeetingNoteHeaderInset : View`

The chosen frame, in the note header, at a size where it is actually a picture.

Sharp, unveiled, and given room of its own between the title block and the action buttons —
which is the whole difference between this and the wash it replaced. It sets the header band's
height, so a note with a banner gets a slightly taller header and a note without one is exactly
as it was.

Deliberately the same proportion and treatment as a strip tile below it: this is the same
picture, and two different croppings of one frame on one screen reads as two frames.

Absent entirely — not a placeholder glyph — when the fetch has not landed or has failed. The
ground alone is a complete header background, so a slow or expired image costs nothing but its
own absence.

Loaded declaratively via `AsyncImage` rather than a manual `URLSession` fetch into an
`NSImage`: the gradient does not need the decoded pixels for anything (it reads `frame.ground`
instead), so the only reason left to fetch this image is to display it, which SwiftUI already
does — and doing it this way keeps a non-`Sendable` `NSImage`/`CGImage` from ever needing to
cross an isolation boundary here.

## struct `MeetingNoteScreenshotStrip : View`

## struct `MeetingNoteScreenshotsSection : View`

## struct `MeetingScreenshotStripRow : View`

The persisted strip, drawn from signed thumbnail URLs. Same shape as the Activity spine's
`SpineMomentsRow` (same tile size, same edge fade) — reusing `SpineStripFade`/`SpineMetrics`
directly rather than duplicating the layout math, but built on `ConversationScreenFrame`
instead of a local `SpineMoment` because there is no local pixel store behind these tiles.

## struct `MeetingScreenshotTile : View`

One strip tile. `AsyncImage` against the signed thumbnail URL; a load failure (most often an
expired URL) shows the same neutral placeholder as "not loaded yet", never a broken-image glyph,
and asks the store once to refetch the persisted set with fresh signatures.
