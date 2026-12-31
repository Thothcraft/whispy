# `leave_flow_widgets.dart`

<small>`pages/settings/widgets/leave_flow_widgets.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/leave_flow_widgets.dart)</small>

## class `LeaveFlowExit`

Shared pieces of the multi-step "leave" flows (delete account, cancel subscription).

Each step is its own pushed route, so the iOS edge swipe and Android system back step back
one step, exactly like the leading [OmiBackButton].
Remembers the flow's first route so a later step can leave the whole flow at once.

## class `LeaveFlowStepScaffold extends StatelessWidget`

One step of a leave flow: back button, step indicator, a large title and subtitle, the step's
body and a bottom action area.

Title, subtitle and [body] scroll together above [actions], which stay on screen at every text
size (cancelling must always be reachable). So [body] must not scroll on its own: pass a
`Column`, not a `ListView`.

### `build(BuildContext context)`

## class `_StepIndicator extends StatelessWidget`

### `build(BuildContext context)`

## class `LeaveFlowReasonTile extends StatelessWidget`

A selectable reason row (radio semantics).

### `build(BuildContext context)`

## class `LeaveFlowConsequenceRow extends StatelessWidget`

A row that states one consequence of leaving.

### `build(BuildContext context)`

## class `LeaveFlowNotice extends StatelessWidget`

A tinted notice box (warning or danger) above a step's list.

### `build(BuildContext context)`

## class `LeaveFlowTextField extends StatelessWidget`

The multi-line feedback field of a leave flow.

### `build(BuildContext context)`

## class `_IconBadge extends StatelessWidget`

### `build(BuildContext context)`
