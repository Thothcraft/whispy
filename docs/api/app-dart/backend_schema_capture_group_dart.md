# `capture_group.dart`

<small>`backend/schema/capture_group.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/capture_group.dart)</small>

## class `CaptureGroupMember`

One device's recording inside a [CaptureGroup].

## class `CaptureGroup`

Conversations from different capture surfaces (desktop, pendant, phone)
that recorded one real-world event. Server-authored only after the
captures are shown to share speech, and identical on every member; [id] is
the event identity and survives a change of [primaryId].
