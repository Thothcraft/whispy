# `entity_page.dart`

<small>`pages/entities/entity_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/entities/entity_page.dart)</small>

## class `EntityPage extends StatefulWidget`

A person, organization or project page that Omi keeps current: a short summary, the open
threads, what Omi knows (each fact with its source), and recent conversations. One template
for every entity type; sections without content are left out.

## class `_EntityPageState extends State<EntityPage>`

### `initState()`

### `_refresh()`

### `setState(()`

### `_correct(EntityPageData page)`

### `build(BuildContext context)`

### `_sections(BuildContext context, EntityPageData page)`

## class `_Header extends StatelessWidget`

### `build(BuildContext context)`

## class `_CorrectionSheet extends StatefulWidget`

"What's not right?": free text that becomes a fact only the user can overrule.

## class `_CorrectionSheetState extends State<_CorrectionSheet>`

### `dispose()`

### `build(BuildContext context)`

## class `_EntityPill extends StatelessWidget`

### `build(BuildContext context)`

## class `_LinkRow extends StatelessWidget`

### `build(BuildContext context)`

## class `_ListRow extends StatelessWidget`

### `build(BuildContext context)`

## class `_FactRow extends StatelessWidget`

### `build(BuildContext context)`
