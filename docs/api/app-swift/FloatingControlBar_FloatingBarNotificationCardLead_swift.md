# `FloatingBarNotificationCardLead.swift`

<small>`FloatingControlBar/FloatingBarNotificationCardLead.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingBarNotificationCardLead.swift)</small>

## struct `FloatingBarNotificationCardLead : View`

Lead of the generic floating-bar notification card: kind glyph plus the
category-aware copy stack. Extracted so `FloatingControlBarView` does not
grow past the product-file line-count freeze while the title/body layout
learns not to shout the Settings category louder than the actual content.
