# `MediaPlaybackIdleExemption.swift`

<small>`ProactiveAssistants/Core/MediaPlaybackIdleExemption.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Core/MediaPlaybackIdleExemption.swift)</small>

## enum `MediaPlaybackIdlePolicy`

Watching a movie is not being away from the machine.

The capture loop's idle gate reads HID idle time, and a person watching video
produces no HID input — so after 60 quiet seconds every capture tick was skipped
and the proactive assistants went blind exactly when the user asked "why no nudges
while I watch TikTok for an hour?" (measured live: 14 idle-skip cycles in one
movie hour, near-zero analyses at Maximum frequency).

The system already knows the difference: video players and browsers hold a
power-management assertion that prevents display sleep while media plays
(`PreventUserIdleDisplaySleep`, or the legacy `NoDisplaySleepAssertion`). While any
other process holds one, the display would stay lit for a human who is presumed to
be watching — the same presumption the idle gate should make.

## class `MediaPlaybackDetector`

Polls the power-management assertion table, cached so the capture loop's fast tick
does not shell into IOKit every second.

### `isDisplaySleepPrevented(now: Date = Date())`
