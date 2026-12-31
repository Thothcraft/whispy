# `MeetingMemoryBrief.swift`

<small>`CalendarMeetingContext/MeetingMemoryBrief.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/CalendarMeetingContext/MeetingMemoryBrief.swift)</small>

## struct `ConversationMeetingIdentity : Equatable`

Calendar identity retained by a conversation, never inferred from its generated title.

## struct `MeetingMemoryBriefFact : Equatable, Identifiable`

## enum `Kind : Equatable`

## struct `MeetingMemoryBrief : Equatable`

## enum `MeetingMemoryBriefComposer`

A conservative, no-model pilot. Weak identity yields no brief, not a plausible-looking guess.

## enum `MeetingFollowUpDraftComposer`

Review-only text from explicit, cited user commitments in one completed meeting.
No recipient is inferred and nothing is sent by this composer.
