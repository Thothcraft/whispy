# `FollowUpChip.swift`

<small>`Chat/FollowUpChip.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/FollowUpChip.swift)</small>

## struct `FollowUpChip : View`

The one grounded next question under an answer, as a chip you can tap.

It is a chip rather than a sentence in the prose because the measurement it
exists for is whether the reader takes it: a tap is an unambiguous accept,
and it sends the exact question Omi offered rather than whatever the reader
retypes. The secondary hint appears only where push-to-talk is actually
available — offering a shortcut that does nothing on this surface is worse
than offering none.

## enum `Palette`

## enum `FollowUpChipTap`
