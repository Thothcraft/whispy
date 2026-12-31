# `messaging_channels.dart`

<small>`backend/http/api/messaging_channels.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/messaging_channels.dart)</small>

## class `MessagingChannelsApi`

Chat-app links (`/v1/messaging/*`): mint a one-time link proof, list, unlink, and the per-link
"show in app" switch. Every call returns a typed [ApiResult].

Minting answers 403 while the channel gateway is off, outside the rollout cohort, or without
the Pro entitlement, and 409 when the channel's seats are full (the backend then puts the
account on that channel's waitlist). Listing and unlinking stay available after entitlement loss so a user can
always disconnect.

### `_object(String body)`
