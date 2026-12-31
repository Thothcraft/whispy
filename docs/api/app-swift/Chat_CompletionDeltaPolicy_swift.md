# `CompletionDeltaPolicy.swift`

<small>`Chat/CompletionDeltaPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/CompletionDeltaPolicy.swift)</small>

## enum `CompletionDeltaPolicy`

Selection and rendering rules for background-completion deltas injected into
live conversation surfaces.

A delta tells the model "background work finished; here is what it produced."
Two properties are load-bearing for voice:
- **Only real completions qualify.** Cancelled, timed-out, orphaned and failed
runs are not completed work; injecting them as "newly completed" nudges the
model to weave a dead thread into whatever it is answering.
- **Age must be visible.** A completion is anchored to the question that
spawned it, which may be many minutes stale by the time a live session
accepts it. The model cannot judge relevance without the wall-clock age and
the originating prompt; without them it treats an hour-old answer as fresh
(measured 2026-09-04: a stale verification thread re-erupted mid-conversation
on an unrelated turn).
