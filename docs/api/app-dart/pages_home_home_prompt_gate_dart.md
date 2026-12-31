# `home_prompt_gate.dart`

<small>`pages/home/home_prompt_gate.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/home_prompt_gate.dart)</small>

## class `HomePromptGate`

Connects [PromptQueue] to the home shell's state: sets [PromptQueue.blocked] from the capture,
device and call state, and pumps the queue whenever that state changes so a held prompt appears
as soon as the person is free.

### `detach()`

### `_onChanged()`

Capture notifies often (every transcript segment), so this only pumps when something is waiting
and nothing is on screen; [PromptQueue.pump] re-checks the hold and each prompt's condition.
