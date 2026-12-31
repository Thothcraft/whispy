# `integration_selection_card.dart`

<small>`pages/settings/integration_selection_card.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/integration_selection_card.dart)</small>

## class `IntegrationSelectionCard extends StatelessWidget`

One choice in a task-integration picker (Asana workspace/project, ClickUp team/space/list).

The whole card is a single ≥48pt button that screen readers announce as selected or not, so the
pickers read like a radio group rather than a column of unlabeled boxes.

### `build(BuildContext context)`

## class `IntegrationSelectionEmpty extends StatelessWidget`

The note a task-integration picker shows when it has nothing to choose from.

### `build(BuildContext context)`

## class `IntegrationConnectedBanner extends StatelessWidget`

"Connected as …" banner above a task-integration picker.

### `build(BuildContext context)`

## enum `IntegrationChipTone`

## class `IntegrationStatusChip extends StatelessWidget`

The small pill at the end of an integration row ("Connect", "Disconnect", "Coming Soon"). The row
is the tap target; the pill only labels what a tap does.

### `build(BuildContext context)`

### `final(background, foreground) = switch (tone)`
