# `VoiceTypeWakeWordProbeSchedule.swift`

<small>`FloatingControlBar/VoiceTyping/VoiceTypeWakeWordProbeSchedule.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceTyping/VoiceTypeWakeWordProbeSchedule.swift)</small>

## struct `VoiceTypeWakeWordProbeSchedule : Equatable`

When, during a hold, the opening of the turn is decoded once to listen for
the wake word.

Nothing is typed while the key is held, so this is not about latency. It is
about spend and about feedback: a dictation on the realtime-hub route would
otherwise stream every minute of the hold to a model whose answer is going
to be cancelled, and the user would get no sign that "type" was heard until
the paste. Probes fire at the voiced-byte thresholds below (five attempts
through ~2.3 s of voice), scheduled by *voiced* audio rather than by time —
a locked turn can open with seconds of room tone — and each decodes only
the first few seconds, so the cost is bounded however long the hold.

The probe is advisory. The closing transcript decides the turn on its own,
so a missed or misheard probe costs nothing but the early hub release.
