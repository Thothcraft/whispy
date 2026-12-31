# `capture_groups.dart`

<small>`utils/conversations/capture_groups.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/conversations/capture_groups.dart)</small>

## class `CaptureRecording`

One device's recording of the event a conversation belongs to.

## Functions

### `collapse(List<ServerConversation> conversations)`

One row per capture group, built only from [conversations] (the rows the
client has loaded and would otherwise show), keeping their order.

The representative is the member whose id is the group's `primary_id`
when it is loaded, otherwise the first loaded member in list order. A
member whose group has no other loaded member is shown as itself:
grouping may hide a duplicate, never a conversation.

### `collapsedAwayIds(List<ServerConversation> conversations)`

Ids in [conversations] that [collapse] hides behind their event's row.

### `_representativeIds(List<ServerConversation> conversations)`

Group id -> the member shown for it, for groups with two or more loaded members.

### `distinctSources(ServerConversation conversation)`

Distinct wire sources that recorded [conversation]'s event, in the order
the server lists members. Empty when no other device recorded it.

### `recordings(ServerConversation conversation)`

The recordings to list on [conversation]'s detail, in the order they started.

Empty unless the event has another recording: a group of one is just a
conversation. Built from the server's membership rather than the loaded
list, so a member the list has not paged in is still listed.
