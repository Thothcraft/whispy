# `RealtimeHubSession.swift`

<small>`FloatingControlBar/RealtimeHubSession.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubSession.swift)</small>

## enum `HubAuth`

How the client authenticates to the realtime provider:
• byokKey   — the user's own provider key (Phase 1, client-direct, no backend)
• ephemeral — a short-lived token minted by the omi backend (Phase 2, managed)
OpenAI takes either as the `Authorization: Bearer` value. Gemini differs: a BYOK
key uses `?key=` on the normal BidiGenerateContent endpoint; an ephemeral token
uses `?access_token=` on the BidiGenerateContentConstrained endpoint (v1alpha).

## enum `RealtimeHubBargeInStrategy : Equatable`

## enum `RealtimeBackgroundContextDeliveryResult : Equatable, Sendable`

## struct `RealtimeHubInputLifecycleSnapshot : Equatable`

## class `RealtimeHubSession : NSObject, @unchecked Sendable`

### `setTestingForcedSendError(_ error: Error?)`

### `start()`

### `detach()`

Stop delivering events to the delegate. Used when the controller intentionally
drops this socket (barge-in / cancel reconnect) so its teardown close/error
can't reach the controller and tear down the replacement session.

### `stop()`

### `beginStopOnQueue()`

### `cancelActiveResponse()`

Barge-in: cancel any in-flight reply so a new turn starts clean. Prevents the
OpenAI "Conversation already has an active response in progress" error and a
dangling Gemini activity window (which the server aborts with close 1008).

### `sendAudio(_ pcm: Data)`

Feed mic PCM16 mono at `requiredInputSampleRate` (caller resamples).

### `inputLifecycleSnapshot()`

### `markReadyForTesting()`

### `receiveOpenAIEventForTesting(_ event: [String: Any])`

### `activityWindowOpen()`

TEST SEAM (ptt_test_turn only, bridge is non-prod-only): inject the probe text as
realtime user input so the model answers the forced transcript instead of the
fixture audio — the harness feeds a sine tone, and without this the model replies
to a beep in whatever language it hallucinates. Gemini: text rides the open
activity window (same rule as video frames). OpenAI: a user message item is
appended before the audio commit.
TEST SEAM (ptt_test_turn only): queue-synced snapshot of whether this session can
accept in-turn input right now. Gemini needs the speech-activity window open;
OpenAI only needs the socket. The headless turn waits on this before injecting
text/committing — beginTurn may defer activityStart during a seed-stale reconnect,
and an activityEnd without a window is a Gemini policy-close (1008).

### `sendTestTextInput(_ text: String)`

### `sendSpokenCommand(_ text: String)`

A hands-free command whose words are already transcribed. The wake word rides the
ambient transcript, so by the time it fires the spoken audio has long passed; what it
needs from the session is the *exchange* — a spoken answer, native barge-in, and
follow-ups in the same turn — not another pass at recognising the words.

### `sendBackgroundAgentContext(_ text: String)`

Silently appends completed background-agent context to the conversation.
No response is requested — the model uses it on its next turn.

OpenAI has a real mid-session system-message role, so background reference
material cannot become a competing user request. Gemini Live exposes no
equivalent after setup: its realtime text shares the user's activity stream
and modality ordering is explicitly not guaranteed. Sending there can steal
the next spoken turn, so Gemini returns `unsupported` without writing bytes.
The completion/card remains available through its canonical UI/tool surface.

### `sendTrustedTurnInstruction(_ text: String)`

Same confirmed, non-buffering contract as `sendBackgroundAgentContext`.
OpenAI parks the text for this turn's `response.create` `instructions`
(not a durable conversation item). Gemini sends it only inside an open
activity window, or parks it for `beginInputTurn` / `commitInputTurnNow`
to flush before `activityEnd`. A closed socket still refuses.

### `clearTrustedTurnInstruction()`

### `commitInputTurn()`

### `abandonInputTurn()`

Abandon the current turn without expecting a reply (silent tap / cancel). No
teardown — closes the activity window and leaves the reply gated off, so the
model never answers the silence and the warm socket (with context) is kept.

### `setInputTranscriptionLanguage(_ code: String?)`

Set (or clear, with nil) the input transcription language for this turn. Sends a
full idempotent session.update — partial nested updates have murkier merge
semantics, and the payload is deterministic anyway. Call BEFORE commitInputTurn();
both hop to `q`, so FIFO ordering guarantees the update lands first. All state
mutation happens on `q` (same discipline as every other send-path member).

### `split(_ arr: Any?) -> (text: Int, audio: Int, image: Int)`

## extension `RealtimeHubSession : URLSessionWebSocketDelegate`

### `urlSession(_ session: URLSession, task: URLSessionTask, didCompleteWithError error: Error?)`
