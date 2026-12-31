# `agent_run_blocks.dart`

<small>`pages/chat/widgets/content_blocks/agent_run_blocks.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/content_blocks/agent_run_blocks.dart)</small>

## class `AgentSpawnBlock extends StatelessWidget`

Mobile counterparts of the desktop `AgentSpawnCard` / `AgentCompletionCard`.

A background agent run is started and inspected on the desktop, so these
carry no "open" destination the way the goal and memory links do — a phone
cannot attach to that session. They are deliberately read-only: the point is
that a run the user started still reads as a run in the transcript on their
phone, instead of collapsing to the bare line "Agent started - <title>".

### `build(BuildContext context)`

## class `AgentCompletionBlock extends StatelessWidget`

### `build(BuildContext context)`

## class `_AgentRunCard extends StatelessWidget`

### `build(BuildContext context)`
