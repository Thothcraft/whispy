# `NotificationSpeech.swift`

<small>`ProactiveAssistants/Services/NotificationSpeech.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Services/NotificationSpeech.swift)</small>

## enum `NotificationSpeech`

Decides whether a delivered proactive notification is also spoken out loud, and what
exactly is said.

Off by default: a voice in a quiet room is a far bigger intrusion than a banner, so
speech only ever comes from an explicit opt-in (Advanced settings → Preferences).
Pure policy so the default-off contract and the spoken text are testable without a
speech synthesizer or a delivered banner.

## class `NotificationSpeechOnDelivery`

### `notificationWasPresented()`
