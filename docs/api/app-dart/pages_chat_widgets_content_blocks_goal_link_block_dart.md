# `goal_link_block.dart`

<small>`pages/chat/widgets/content_blocks/goal_link_block.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/content_blocks/goal_link_block.dart)</small>

## class `GoalLinkBlock extends StatelessWidget`

Renders a `goalLink` block.

Mobile has no goal detail route (goals live as a flat list behind
[GoalsProvider] and are rendered inline by the goals widget), so the block
opens a bottom sheet with the resolved goal's title and progress instead of
inventing a navigation destination. A goal that is not in the loaded list
renders the unavailable state rather than a dead button.

### `_resolve(GoalsProvider provider)`

### `build(BuildContext context)`

### `_showGoalSheet(BuildContext context, Goal goal)`

### `_format(double value)`
