# `home_rows.dart`

<small>`pages/conversations/home_rows.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/home_rows.dart)</small>

## enum `HomeStep`

What a Home row that is not finished yet is waiting on, least advanced first.
A run of such rows shows its least advanced step. Confirmed placement keeps
failures only in Activity; rollback retains the previous terminal Home rows.

### `resolve(ServerConversation c)`

### `processingStep(HomeRow row)`

### `flush()`

### `homeStepOf(c) == HomeStep.failed)`

## class `HomeRow`

A display row only: neither episodes nor conversations are mutated or persisted.

## class `HomeEpisodeLayout`

After an outage deadline, keep the grouping already painted until a refresh
boundary. Content remains current; late membership cannot absorb visible rows
or move an existing episode to another day. Source rows remain independently
available, including members restored by the list acknowledgement adapter.

### `_update(Episode previous, Episode latest)`

## Functions

### `isFailedConversation(ServerConversation c)`

The one answer to "did this conversation fail?" (X5), for Home, Activity, the bell and the
conversation page. A v3 conversation's tile state wins: the server sets it for Home, and a v3
conversation can be `completed` with a failed tile. Without one, failed status and the server's
failed Home projection decide. A failed conversation belongs to Activity, not Home.

### `localHomeDay(DateTime at)`

### `homeStepOf(ServerConversation c)`

The step a conversation row is waiting on, or null when it is finished and may show
as its own Home row. The server's `home_step` wins; older servers fall back to the
row's status, an empty capture, or a stand-in title. A [HomeStep.failed] result is
terminal and must never be folded into a processing run.

### `_episodeStepOf(ServerConversation c)`

The step an episode row may paint for a pending member: a member's failure never
becomes the episode's failed processing row; the episode keeps
waiting for its remaining members.
