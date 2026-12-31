# `MeetingFrameSelector.swift`

<small>`MeetingScreenshots/MeetingFrameSelector.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MeetingScreenshots/MeetingFrameSelector.swift)</small>

## struct `MeetingScreenshotSelectionWindow : Equatable, Sendable`

The wall-clock interval in which a conversation is known to contain transcript content.

`started_at...finished_at` is a capture lifecycle envelope, not a content interval: legacy
listen conversations can retain an early socket origin across a rollover. Transcript offsets
are only projected onto that origin when the origin is independently trustworthy (desktop
`/from-segments`, audio-timeline v2) or when the projection agrees with `finished_at`.

The server recomputes this window (`routers/screen_frames.py` `_trusted_content_window`) and
stamps its fingerprint on the adjudicated set. The two must agree to the millisecond, or a note
opened after finalization re-selects and re-uploads a set the server already judged. So the
arithmetic here follows the server's exactly: microsecond origin, offsets rounded to whole
microseconds half-to-even (`timedelta(seconds=)`), and milliseconds rounded half-to-even
(`round(dt.timestamp() * 1000)`). The tolerance is the server's too.

### `contains(_ date: Date)`

## struct `MeetingFrameCandidate : Identifiable, Equatable, Sendable`

One frame that survived the deterministic filter. Deliberately the same seven columns
`SpineMoment` carries, plus the text the similarity pass needs, so a candidate can be handed
straight to the existing thumbnail loader without a second query.

## enum `MeetingFrameDenylist`

Apps whose frames may never become a candidate, whatever any model later thinks of them.

**This list is the load-bearing privacy layer, not the model.** The judge is a second opinion:
in the measured control it published frames it had itself labelled sensitive, so it cannot be
the only thing standing between a password manager and a note.

## enum `MeetingFrameSelector`

## struct `Outcome : Sendable`
