# `capture_state_labels.dart`

<small>`pages/conversations/capture_state_labels.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/capture_state_labels.dart)</small>

## enum `CaptureDisplayState`

What a live or just-finished capture is doing, as the reader should see it (hub audit #25).

The in-progress card on the conversations list, the capturing page and the processing page all
name a state through [captureStateLabel], so the same moment never has two names:

| State                        | Label                        | When                                           |
|------------------------------|------------------------------|------------------------------------------------|
| [listening]                  | Listening                    | live capture with live transcription           |
| [capturing]                  | Capturing                    | live capture from a camera device (photos)     |
| [recording]                  | Recording                    | audio saved for later (no live transcription)  |
| [paused]                     | Paused                       | the reader paused, or the OS interrupted audio (a call, another app) |
| [muted]                      | Muted                        | the device's mic is muted                      |
| [connecting]                 | Connecting…                  | a pendant link is being verified before it can claim Listening |
| [noAudio]                    | No audio from pendant        | the pendant is connected but its audio never arrived and recovery is exhausted |
| [reconnecting]               | Reconnecting…                | the transcription connection dropped and is being restored |
| [bufferingOffline]           | Offline, buffering (· 3m)    | a custom speech endpoint is unreachable; audio is kept locally |
| [transcriptionUnavailable]   | Not transcribing             | the server said live transcription cannot run; the WAL keeps recording regardless — the recovery banner carries the full outage sentence |
| [processing]                 | Processing                   | capture ended; the conversation is being made  |

An audio-session interruption is **Paused**, not Reconnecting: nothing is reconnecting, the OS
took the microphone.

## class `CaptureCardCopy`

What the Home live card says for a state: a short [status] (line 1, must fit one line at 320pt
and 1.3x text in English), an optional [detail] (line 2, after the timer), and for a problem
the [explanation] its details sheet shows. [warning] marks a problem (amber glyph, tappable).

## enum `CaptureInterruption`

Why phone capture reads `RecordingState.interrupted`. The controller sets it for an OS audio
interruption (a call, Siri, another app: `isCallActive`), for a silent-mic stall and its
restart, and when the transcription socket closes. Only the first is the microphone being
taken; the others are capture recovering on its own. A pause the reader chose wins over all of
them, so Resume stays offered if an interruption lands on a paused recording.
