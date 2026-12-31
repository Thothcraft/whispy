# `FloatingBarNoticePolicy.swift`

<small>`FloatingControlBar/FloatingBarNoticePolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingBarNoticePolicy.swift)</small>

## enum `FloatingBarNoticeLifetime : Equatable`

How long a floating-bar notice stays up. One table for every card the notch presents, so a
new card picks a row here instead of inventing its own timer.

| Notice | Lifetime |
|---|---|
| Confirmation of something the user just did ("Sent", "Copied") | `OmiFeedbackTiming.confirmation` |
| Informational card the user did not ask for | `OmiFeedbackTiming.informational`, paused while hovered |
| Trial / billing card, error card, any card sent `isPersistent` | until acted on or dismissed |

## enum `FloatingBarNoticePolicy`
