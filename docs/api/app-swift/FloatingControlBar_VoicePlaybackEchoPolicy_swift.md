# `VoicePlaybackEchoPolicy.swift`

<small>`FloatingControlBar/VoicePlaybackEchoPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoicePlaybackEchoPolicy.swift)</small>

## enum `VoicePlaybackEchoDecision : Equatable`

## enum `VoicePlaybackEchoPolicy`

Pure policy separating the assistant's own spoken output — heard back through the
microphone — from what a person actually said.

Omi speaks into a room Omi is also recording. Ambient capture returns the playback as a
transcript segment attributed to the primary speaker; observed live,
`Transcript [ADD] Speaker 0: It's 8 57 p.m. on Sunday...` was Omi, not a person. Four
consumers then act on it as if the user had spoken: barge-in halts the very playback
that produced it (three times in one six-turn session, which is why a long answer stops
partway), the wake word can be commanded by an answer carrying the wake phrase, and the
conversation record and memory extraction gain speech nobody said.

Dropping the whole segment is not enough. While Omi is talking there is no pause to
close the transcription window on, so a barge-in lands *inside* the same window as the
playback — measured: `1. Ganges Ganga, India's most sacred river, and a vital water
source. Omi, stop that and tell me the time is.` One 9-second window, two speakers.
Discarding it would eat the interruption, which is the one utterance that must never be
lost. So the match is consumed as a prefix and whatever the user said after it survives.

A prefix rather than a scattered match because that is the physical situation: the user
starts talking after Omi has already been talking. It is also far safer — deleting
matched words wherever they occur would shred an interruption against the common words
("the", "and", "a") in several sentences of playback history.

Errs toward *not* echo throughout. A missed echo costs what the app already does today;
a false echo deletes something the user said.
