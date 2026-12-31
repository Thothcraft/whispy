# `FloatingBarVoicePlaybackService.swift`

<small>`FloatingControlBar/FloatingBarVoicePlaybackService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingBarVoicePlaybackService.swift)</small>

## enum `RealtimeSlowToolAcknowledgementKind : String, CaseIterable, Sendable`

User-facing acknowledgement is selected from the admitted slow tool, never
from transcript text. This keeps the kernel as the only routing authority
while ensuring the user hears something immediately after admission.

## class `FloatingBarVoicePlaybackService : NSObject, AVAudioPlayerDelegate, AVSpeechSynthesizerDelegate`

## enum `OneShotAudienceOutcome : Equatable`

Where an audience-gated one-shot ended up, reported at the point it is decided, so
tests can await the outcome instead of inferring it from timing.

### `recordExternallySpokenText(_ text: String)`

Record speech this app produced through some other engine.

The realtime session plays its own audio rather than routing through this service, so
nothing here would know what was said — and the microphone hears it identically. Left
unrecorded, the model's own answer comes back through ambient capture and is attributed
to the user, which is the exact defect `VoicePlaybackEchoPolicy` exists to prevent.
What matters to the echo check is that Omi said it out loud, not which engine spoke it.
Arrives as a stream, and providers differ on whether each event is the new fragment or
the whole reply so far. Recording every event verbatim would enter the same words over
and over, and a padded history matches more of what a person says — the direction that
deletes real speech. Only the part that extends what was already recorded is kept.

### `playFillerIfEnabled()`

### `playResponseIfEnabled(_ message: ChatMessage?)`

### `updateStreamingResponseIfEnabled(_ message: ChatMessage?, isFinal: Bool)`

### `stop()`

### `playVoiceSample(voiceID: String)`

Play a short preview of the given voice so the user can hear it
when switching voices in settings.

### `stopVoiceSample()`

### `speakOneShot(_ text: String, lease: VoiceOutputLease? = nil, audienceAllows: (() -> Bool)? = nil)`

Synthesize and play a single short phrase via the selected voice. Used by
agent pills to speak a short acknowledgement like "On it" before the agent kicks off.
`audienceAllows` is re-read wherever audio would actually start (after cloud
synthesis and before any system-voice fallback), so speech accepted in private
is dropped if the audience changes while it is being generated.

### `speakBackgroundAgentKickoff()`

### `prewarmBackgroundAgentKickoffPhrases()`

### `prewarmRealtimeSlowToolAcknowledgementPhrases()`

### `preemptFillerIfNeeded(for incomingLane: VoiceOutputLane, turnID: VoiceTurnID)`

## enum `VoicePlaybackStartPolicy`

## struct `SystemSpeechToken : Equatable`

Identity of one AVSpeech utterance. Generation invalidates all callbacks from
an interrupted playback pipeline; lease identity prevents an old utterance
from changing the response state for a newer PTT turn.

## enum `SystemSpeechCallbackPolicy`

## struct `VoiceSynthesisToken : Equatable`

A cloud synthesis must still own the same generation and PTT lease at its
completion boundary. This keeps every cloud-TTS fallback on one auditable
policy instead of letting individual completion handlers revive old speech.

## enum `VoiceSynthesisFallbackPolicy`

## enum `VoiceSampleUnavailable : Error`

## enum `FloatingBarAnswerFailureCopy`

The copy the floating bar shows in place of an answer it could not get.

One home for those strings, because the voice lane must never read them
aloud and the two halves have already drifted once: the empty-response copy
was rewritten while `shouldSpeak` went on matching the retired sentence, so
a voice query that produced nothing had its failure notice spoken. Adding a
line here suppresses it by construction; a copy edit that forgets this type
no longer has a silent failure mode, because the copy *is* this type.
