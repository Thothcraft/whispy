# `review_avatar.dart`

<small>`pages/apps/app_detail/widgets/review_avatar.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/apps/app_detail/widgets/review_avatar.dart)</small>

## class `ReviewAvatar extends StatelessWidget`

Initials avatar rendered entirely locally — no network dependency.

Review reviewer photos are not stored anywhere, so avatars were previously
generated from a third-party service. When that service is unreachable the
image request hangs (never errors), leaving a blank placeholder circle. This
draws a deterministic colored circle with the reviewer's initial instead.

### `_stableHash(String s)`

### `build(BuildContext context)`
