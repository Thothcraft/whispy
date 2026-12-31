# `task_row_parts.dart`

<small>`pages/action_items/widgets/task_row_parts.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/action_items/widgets/task_row_parts.dart)</small>

## class `TaskCompletionMark extends StatelessWidget`

The completion mark of a task row (Tasks page, Home's Today card): a quiet dashed ring while
open, a filled amber disc with a check once done. Decorative — the tappable wrapper around it
carries the semantics.

### `build(BuildContext context)`

## class `TaskSelectionSquare extends StatelessWidget`

Trailing selection box shown only in selection mode: a rounded **square**, a different shape
from the leading completion circle so "selected for a bulk action" never reads as "done".

### `build(BuildContext context)`

## class `_DashedCirclePainter extends CustomPainter`

### `paint(Canvas canvas, Size size)`
