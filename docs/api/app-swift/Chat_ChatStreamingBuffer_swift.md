# `ChatStreamingBuffer.swift`

<small>`Chat/ChatStreamingBuffer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatStreamingBuffer.swift)</small>

## enum `ChatStreamingReveal`

How much of the buffered text one flush lets through.

The wire delivers an answer in bursts — a provider chunk, a whole paragraph
the moment a tool returns — and a flush that dumped everything it had made
the transcript lurch by a sentence at a time and then sit still. Revealing
a bounded slice per flush turns those bursts into a steady flow: a small
backlog drains over a handful of flushes, a large one is let through fast
enough that the reader is never far behind the model, and the tail of every
burst tapers rather than stops.

## class `ChatStreamingBuffer`

### `appendText(messageId: String, text: String, scheduleFlush: @escaping () -> Void)`

### `appendThinking(messageId: String, text: String, scheduleFlush: @escaping () -> Void)`

### `cancelPendingFlush()`

### `finishStreaming(messageId: String)`

Release the raw accumulator for a finished turn.

Called when the authoritative terminal answer replaces the streamed text.
Without this the map grows for the life of the session, and a message id
that streams a second time would resume from the first turn's text.

### `discardPendingSegments(messageId: String)`

Drop only the buffered deltas for a revoked turn. A newer turn may already
share this buffer, so cancelling or flushing the whole queue would either
lose its tokens or apply the stopped turn's late output.

### `scheduleFlush(_ scheduleFlush: @escaping () -> Void)`

Re-arm the flush timer. `flushPaced` leaves a remainder behind on purpose,
and the remainder needs a next flush that no new delta may ever schedule.

## enum `ToolCallBlockUpdater`

Canonical mutation rules for visible tool-call blocks.
Adapter streams may emit multiple lifecycle events for one invocation;
the chat transcript keeps exactly one block per `toolUseId`.

## class `ChatStreamingTailProbe`

Counts projections that leaked text the follow-up tail rule had withheld.

The tail's damage is entirely mid-stream: the authoritative terminal answer overwrites
`message.text` when the turn finishes, so every assertion a flow can make *after* the turn
passes whether or not the chip's question was typed into the prose a token at a time on the way
there. c164760b6b fixed exactly that leak and could be proved only by unit-testing the buffer
directly. This makes the same property observable from a live app: not "the final text is
right", but "no intermediate projection the reader saw ever contained the withheld tail".

It is an observer, not a second projection. It keeps its own raw stream — seeded once from the
message and extended with the deltas the buffer is handed — and calls the shipped
`ChatFollowUpTail.strippingPendingTail` on it. Keeping its own stream is the whole point: the
defect was the buffer re-deriving the projection from its own withheld output, and a probe that
read the buffer's accumulator would have agreed with the bug. Two projections of the same raw
text differ only by the spacing normalizer, which inserts whitespace and never removes a
character, so the comparison is on non-whitespace content and is exact rather than fuzzy.

Nil in production (`ChatStreamingBuffer.init`), so nothing here is a shipped path and the
shipped projection is unchanged.

### `observe(messageId: String, seed: String, delta: String, projection: String)`

- Parameters:
- seed: the message text before this flush wrote to it, used only the first time this probe
sees the message so a resumed turn keeps its prefix.
- delta: the raw tokens this flush is applying.
- projection: what the buffer just wrote to `message.text`.

### `forget(messageId: String)`
