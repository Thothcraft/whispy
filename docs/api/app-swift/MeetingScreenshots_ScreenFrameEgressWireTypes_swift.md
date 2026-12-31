# `ScreenFrameEgressWireTypes.swift`

<small>`MeetingScreenshots/ScreenFrameEgressWireTypes.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MeetingScreenshots/ScreenFrameEgressWireTypes.swift)</small>

## struct `ScreenFrameSubjectWire : Encodable, Sendable, Equatable`

What is being adjudicated for. Only `"conversation"` exists today.

## struct `ScreenFrameCandidateWire : Encodable, Sendable, Equatable`

One candidate frame, canonical bytes and all. `sha256Base64` is a transport check only —
the contract is explicit that the server re-derives its own digest over the decoded bytes
and that digest, not this one, is what any later approval is bound to.

## enum `CodingKeys : String, CodingKey`

## struct `ScreenFrameAdjudicationRequestWire : Encodable, Sendable, Equatable`

The body of `POST /v1/screen-frame-egress/adjudications`. `schemaVersion` is fixed at 1 —
pinned in code, not derived, so a future breaking wire change is a deliberate edit here.

## enum `CodingKeys : String, CodingKey`

## struct `ScreenFrameSettingsWire : Codable, Sendable, Equatable`

The body of both `GET` and `PATCH /v1/screen-frame-egress/settings` — the account-level gate
admission checks read (contract §6). Desktop mirrors this into `UserDefaults`
(`DefaultsKey.meetingNoteScreenshotsEnabled`) as an offline cache so the feature gate and the
Settings toggle are never blocked on the network, but this is the value that is actually true,
shared across every device.

## enum `CodingKeys : String, CodingKey`

## struct `NormalizedRect : Codable, Sendable, Equatable`

A focal region, normalised 0...1 so it survives being drawn at any size.

## struct `ScreenFrameGroundWire : Codable, Sendable, Equatable`

The banner gradient's two stops, computed once server-side over the canonical bytes at
approval time — see `models/screen_frame.py::ScreenFrameGround` and
`utils/screen_frames/palette.py` (a port of `MeetingBannerPalette.swift`). Both this client and
web render their banner gradient from this value rather than each re-deriving it from pixels,
so the two surfaces can never drift apart.

## enum `CodingKeys : String, CodingKey`

## struct `ConversationScreenFrame : Codable, Sendable, Equatable, Identifiable`

One persisted frame. Its pixels are not here — `contentURL`/`thumbnailURL` are signed GCS
URLs, good for `urlExpiresAt` (60 minutes per the contract), after which a caller must
re-fetch the set rather than retry the same URL.

## enum `CodingKeys : String, CodingKey`

## struct `ConversationScreenFrameSet : Codable, Sendable, Equatable`

Everything a conversation currently has to show — at most one banner plus up to six strip
frames, already capped, already ordered, already the only survivors of the server's own
enforcement (contract §7). The client does not re-derive the server's quality verdict, but it
still intersects these frames with its trusted transcript content window before display.

## enum `CodingKeys : String, CodingKey`

## struct `ScreenFrameAdjudicationResponseWire : Decodable, Sendable, Equatable`

The body of `POST /v1/screen-frame-egress/adjudications`'s response. `outcome` is informational
only — a `"no_approved_frames"` outcome and a `"committed"` outcome with an empty `frameSet`
render identically (nothing), so callers do not need to branch on it.

## enum `CodingKeys : String, CodingKey`
