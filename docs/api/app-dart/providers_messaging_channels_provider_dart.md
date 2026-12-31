# `messaging_channels_provider.dart`

<small>`providers/messaging_channels_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/messaging_channels_provider.dart)</small>

## class `ChannelLink`

## enum `ChannelAccess`

What the Chat apps page offers for a channel the account has not linked, from the backend's
`availability` map.

## class `ChannelAvailability`

### `fromJson(Object? row)`

Reads one `availability` value; null when it is not an object with a boolean `available`.

## class `MessagingChannelsProvider extends ChangeNotifier`

Chat-app links for the signed-in account: the gate, the list, and the actions on it.

Every server call returns its [ApiResult] so a page can tell "not allowed" (403), "gone" (404)
and "try again" apart. The list is never blanked by a failed refresh.

### `linkFor(ChatChannel channel)`

### `linkById(String id)`

### `joinWhatsAppWaitlist()`

Remembers the request on this device. There is no waitlist API yet.

### `load()`

Reads the gate and the links. Concurrent callers share one load.

### `_load()`

### `refreshLinks()`

Re-reads the links. Returns the result so a waiting flow can react to a failure.

### `joinWaitlist(ChatChannel channel)`

Joins [channel]'s waitlist. Minting is how: a full channel answers 409 and waitlists the
account. Succeeds with true when waitlisted, or false when a seat was free after all (the
channel is then open to connect).

### `unlink(ChannelLink link)`

Unlinks and forgets the link locally; a 404 means it was already gone.

### `_replace(String id, ChannelLink Function(ChannelLink) change)`
