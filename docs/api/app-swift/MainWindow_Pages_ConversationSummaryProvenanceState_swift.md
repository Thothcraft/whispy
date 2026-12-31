# `ConversationSummaryProvenanceState.swift`

<small>`MainWindow/Pages/ConversationSummaryProvenanceState.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/ConversationSummaryProvenanceState.swift)</small>

## enum `ConversationSummaryProvenanceState`

What to tell the reader about where a conversation's summary came from, and
what to say when there isn't one.

Why this exists

Free-tier conversations are summarized on the user's own Mac. Two gaps
followed from that and both are visible to a shipping user:

1. **No attribution.** `ServerConversation.localSummary` carries the engine
that produced a summary, and until now nothing in the UI read it. A user
could not tell an on-device summary from a server one, which makes the
on-device claim unverifiable from inside the product.
2. **A silent void.** `ConversationSummarySelection` already resolves to
`.empty`, and no view handled that case: `ConversationSummaryBody` fell
through to `OmiMarkdown(text: "")` and rendered nothing at all. A user
whose Mac could not summarize got a title followed by blank space, with
no statement that anything had happened or failed.

The claim this makes, and the claim it refuses to make

Attribution is **per conversation**, never per tier. "Processed on your
device" is not true as a blanket statement: `free_tier_processing_policy`
returns `process_normally` for every non-desktop source, so free mobile
conversations are summarized in the cloud today, and audio transcription is
a separate cloud path on every platform. A badge that reads the provenance
of the conversation in front of the reader is honest; a tier-level privacy
claim covering the same surface would not be.

Pure and view-free so the wording and the branching are testable without
mounting SwiftUI.

## enum `Attribution : Equatable`

## enum `Empty : Equatable`
