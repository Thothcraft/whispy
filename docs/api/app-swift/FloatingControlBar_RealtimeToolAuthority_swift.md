# `RealtimeToolAuthority.swift`

<small>`FloatingControlBar/RealtimeToolAuthority.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeToolAuthority.swift)</small>

## struct `RealtimeAuthorizedToolInvocation`

## enum `RealtimeAuthorizedToolOwnership`

## enum `RealtimeExternalRunTerminalPolicy`

## enum `VoiceTurnJournalStatusPolicy`

Journal status as a total function of the reducer's terminal reason and the
turn's full-answer delivery state.

The journal is the model's only memory across push-to-talk presses, and the
kernel prompt calls it canonical. A turn that was cut off — barge-in, provider
error, timeout — must therefore not be recorded as a completed answer: the
model reads its own half-sentence back as finished work and re-asks or moves on.

The inverse lie is just as corrosive: a reply whose audio fully drained before
the user spoke again was heard in full, and journaling it `.failed` teaches the
model its own delivered answer was cut off — so it re-delivers or "corrects"
that answer turns later, out of context (measured on 2026-09-04: three fully
spoken replies in one session journaled `interrupted_by_barge_in` failures,
followed by exactly that recurrence). A barge-in after playback drained is an
interruption of the *silence*, not of the answer, and journals `.completed`.

Delivery also gates `.success` itself: a turn the reducer terminalized without
any full-answer playback draining never delivered its answer, and journals
`.failed` (#12743: the 12:45 potion answer was sealed `.completed` while only
"Let me verify." was ever spoken). The turn-done funnel writes while playback
is still pending — that optimistic `.completed` is corrected by the reducer's
terminal through `VoiceJournalSealedRowRevisionPolicy`, never by reading
"still draining" as "never played".

`KernelJournalTurnStatus` has no `cancelled` case, so every non-delivered
non-success reason maps to `.failed` and the precise reason travels in
`metadata.terminalReason`. That distinction matters for measurement (a barge-in
is not a defect), never for whether the turn may claim completion.

## enum `AnswerDelivery`

What the writer knows about full-answer playback delivery when it computes
the assistant row's status.

## enum `VoiceJournalSealedRowRevisionPolicy`

Whether the reducer's terminal may revise an assistant row the turn-done
funnel already sealed `.completed`.

The funnel journals at provider-response-finish — before the reducer's
playback fence resolves — so a `.success` row is optimistic by design. When
the reducer later terminalizes without having delivered the answer (playback
failed, a barge-in cut the reply before it drained, or `.success` with no
full-answer playback at all), the sealed row must stop claiming a completed
answer: the journal is the model's only memory, and a completed row for an
unheard answer is how later turns believe the user was answered (#12743).

Delivered outcomes never revise: a barge-in after playback drained
interrupts the silence, not the answer (#12730 semantics), and a later
journal failure must not rewrite a delivered response as missing. Reasons
outside the delivery set either never reach a sealed row (capture-time
journaling already carries their outcome) or must not be reinterpreted
after the fact.

## struct `Revision : Equatable`

## enum `RealtimeExternalRunPromptPolicy`

## enum `Source : Equatable`

## struct `Selection : Equatable`

## enum `RealtimePermissionToolIdentityPolicy`

## enum `RealtimeAutomationTranscriptOverridePolicy`

`ptt_test_turn` injects text as the authoritative user request while still
exercising the real provider, reducer, kernel, and native-tool path. Live
providers may emit a bogus input transcription for the synthetic silence
used to keep their activity window valid. That transport artifact must not
replace the exact harness request used for authorization or persistence.

## struct `Selection : Equatable`

## enum `RealtimeAutomationTurnHarness`

## enum `RealtimePermissionTranscriptSettlementPolicy`

Voice providers do not have a uniform "input transcript final" event. OpenAI
eventually emits a final, while Gemini Live may only send non-final updates
before it proposes a native permission tool. A permission proposal therefore
collects the bounded live-transcription window, then requires the stream to
be quiet rather than deriving authority from the provider's type-only tool
arguments. Waiting through the complete window matters: an early quiet gap
must not authorize before a later suffix can name a non-Omi app. The bounded
wait keeps the provider's tool turn moving and never converts missing context
into an Omi permission request.

## enum `Decision : Equatable`

## enum `RealtimeToolTurnOwnership`

## enum `RealtimeExternalToolInvocationIdentity`

## enum `RealtimeAuthorizedInvocationReplayGate`
