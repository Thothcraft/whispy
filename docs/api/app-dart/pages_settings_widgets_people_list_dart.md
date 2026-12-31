# `people_list.dart`

<small>`pages/settings/widgets/people_list.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/people_list.dart)</small>

## enum `PeopleFilter`

## class `PeopleList extends StatefulWidget`

The one People list, hosted by Settings → People and by the People scope in global search.

Everything inside is shared: filter chips (only those that narrow the list), the Pinned / Recent /
Not Heard Yet groups, the row (meter, reason, pin glyph), leading swipe to pin, trailing swipe to
delete, the long-press menu, and tapping a row to push [PersonDetailPage]. Hosts add their own
chrome through [leading] and [trailing], decide whether selection and the Clean Up banner exist,
and own the search [query].

## class `_PeopleListState extends State<PeopleList>`

### `_setFilter(PeopleFilter filter)`

### `_showRowMenu(Person person, PeopleProvider provider)`

### `_byRecency(Person a, Person b)`

Heard people first (newest first), then those with no conversations, then by name.

### `_clear()`

### `build(BuildContext context)`

### `_filters(PeopleProvider provider)`

Chips that narrow the list, each with its count. Only drawn when at least one would narrow it.

### `_groups(List<Person> people, PeopleProvider provider)`

### `_card(List<Widget> rows)`

Rows in one rounded card, with hairlines inset past the avatar.

## class `_CleanUpBanner extends StatelessWidget`

### `build(BuildContext context)`

## class `PersonRow extends StatelessWidget`

One person: avatar, name (pin glyph when pinned), last heard, and on the second line the
confidence meter with the reason for it. Leading swipe pins, trailing swipe deletes (confirmed).

### `build(BuildContext context)`

## Functions

### `matchesPeopleFilter(Person p, PeopleFilter filter) => switch (filter)`

### `visiblePeople(Iterable<Person> people, String query, PeopleFilter filter)`

The rows shown for a query and filter, shared by the list and its selection toolbar.

### `confirmAndDeletePeople(BuildContext context, PeopleProvider provider, List<Person> people)`

Confirms, then deletes. A single pinned person gets a confirm that says so and names them; pinned
people are never part of a bulk delete. True when every person was deleted.

### `togglePersonPinned(BuildContext context, PeopleProvider provider, Person person)`

Pins or unpins with a confirm toast; the provider rolls back and an error shows if the server refuses.
