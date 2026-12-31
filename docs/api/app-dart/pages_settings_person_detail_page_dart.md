# `person_detail_page.dart`

<small>`pages/settings/person_detail_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/person_detail_page.dart)</small>

## class `PersonDetailPage extends StatefulWidget`

One person: what Omi knows about them (conversations, talk time, voice samples) and every
conversation they are in, newest first.

## class `_PersonDetailPageState extends State<PersonDetailPage>`

### `initState()`

### `dispose()`

### `_loadMore()`

### `setState(()`

### `_open(ServerConversation conversation)`

### `_confirmDeleteSample(PeopleProvider provider, int personIdx, Person person, int sampleIdx)`

### `_confirmDeletePerson(PeopleProvider provider, Person person)`

A pinned person gets the name-bearing confirm; this is the only way to delete one.

### `_refresh()`

Pull-to-refresh: the person's stats and the first page of conversations.

### `build(BuildContext context)`

## class `_Header extends StatelessWidget`

Large avatar, name, and what Omi knows of their voice.

### `build(BuildContext context)`

## class `_ConfidencePill extends StatelessWidget`

The meter, its level and "Why?", as one button that opens the evidence sheet.

### `build(BuildContext context)`

## class `_Card extends StatelessWidget`

Rows in one rounded card, separated by hairlines.

### `build(BuildContext context)`

## class `_ConversationRow extends StatelessWidget`

### `build(BuildContext context)`

## class `_Stat extends StatelessWidget`

### `build(BuildContext context)`

## class `PersonSampleRow extends StatelessWidget`

One voice sample: tapping the row (or its play button) plays or pauses it; delete is the
labelled trailing control, behind a confirmation.

### `build(BuildContext context)`
