# `person_avatar.dart`

<small>`pages/settings/widgets/person_avatar.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/person_avatar.dart)</small>

## class `PersonAvatar extends StatelessWidget`

A person's initials on a muted speaker colour, stable for their id (list order and deletes do
not recolour anyone). A small badge says whether Omi knows their voice: green when it is
ready, amber while a saved sample is still processing, none when it has not been learned.

Decorative for accessibility: the row or header that holds it names the person and the voice
status.

### `initials(String name)`

### `colorFor(String id)`

### `build(BuildContext context)`
