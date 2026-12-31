# `prompt_queue.dart`

<small>`ui/prompts/prompt_queue.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/prompts/prompt_queue.dart)</small>

## class `PromptQueue`

One modal prompt at a time, in priority order, never while the user is busy
(docs/ux-contract.md §14).

Startup and background prompts — upgrade alert, announcements, changelog, device tutorial,
firmware notice, plan sheet, review request — are enqueued here instead of calling `showDialog`
themselves. The queue:
* shows one prompt, waits for it to close, then shows the next;
* orders by [PromptPriority], then arrival;
* drops a second [enqueue] with an id that is already queued or showing;
* holds everything while [blocked] is true (the home shell sets it for recording, a call or a
firmware update) and while a prompt's own `canShowNow` says no, re-checking on [pump].

```dart
PromptQueue.instance.enqueue(
'changelog-1.0.543',
PromptPriority.normal,
show: (context) => ChangelogSheet.show(context),
);
```

### `_defaultContext()`

### `remove(String id)`

Drops a queued prompt that is no longer relevant. Has no effect on the prompt on screen.

### `pump()`

Tries to show the next eligible prompt. Call after [blocked] or a `canShowNow` condition may
have changed (recording stopped, device connected). Safe to call at any time.

### `_present(_QueuedPrompt prompt, BuildContext context)`

### `_schedulePump()`

### `scheduleMicrotask(()`

### `_sortedPending()`

### `reset()`

## class `_QueuedPrompt`
