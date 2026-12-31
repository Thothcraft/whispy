# `AnalyticsManager+QuestionOrigin.swift`

<small>`Analytics/AnalyticsManager+QuestionOrigin.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Analytics/AnalyticsManager+QuestionOrigin.swift)</small>

## extension `AnalyticsManager`

### `questionOriginating(_ origin: QuestionOrigin)`

Arm the origin for the next accepted question.

A chip cannot pass the origin down the send path: the send funnels through
`chatMessageSent` / `floatingBarQuerySent`, which every other caller shares.
Arming it immediately before the send that emits keeps the attribution at
the tap, and consuming it on the first emit means a send the provider
rejects can never mislabel a later, unrelated question.

### `consumeQuestionOrigin()`

The origin for the question being emitted right now, consumed so it
applies to exactly one event.

### `questionOriginationAborted()`

Drop an armed origin whose dispatch never reached a question at all.

The arm is one-shot but it does not expire: a dispatch that returns before
anything is sent — no floating window, no provider, a voice turn already
handed off — emits no `question_asked` to consume it, so the arm survives
and stamps `followup` on the next, unrelated question the user asks. The
surface that armed it is the one that knows the send never happened.

## enum `QuestionOrigin : String, Sendable`

What prompted a question. `unprompted` is the default and covers every
question the user typed or spoke on their own.

## enum `QuestionOriginContext`
