# `ChatPromptTimelineModel.swift`

<small>`MainWindow/Components/ChatPromptTimelineModel.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatPromptTimelineModel.swift)</small>

## struct `ChatPromptMark : Identifiable, Equatable`

One user prompt on the transcript timeline: the text the hover card shows,
and where the prompt sits in the transcript as a fraction of the document's
scrollable height.

## struct `ChatPromptSource : Identifiable, Equatable`

One user prompt's text, paired with the reply it drew. Derived from the
transcript alone, so it survives every scroll and every point the document
grows while omi is answering.

## enum `ChatPromptTimelineModel`

Turns a transcript plus whatever row geometry has been measured into the
marks the timeline draws. Pure, so the whole placement story is exercised
without a scroll view.

The two halves are deliberately separate. Reading the transcript's text is
linear in the whole conversation; placing the marks is arithmetic over the
prompts alone. Only the second half reruns as the document grows.
