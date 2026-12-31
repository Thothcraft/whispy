# `feedback_prompt_policy.dart`

<small>`pages/conversation_detail/widgets/feedback_prompt_policy.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/feedback_prompt_policy.dart)</small>

## enum `FeedbackPromptKind`

## class `FeedbackPromptPolicy`

Local sampling and suppression policy for sparse feedback prompts.

The budget is shared by all feedback kinds, so a summary and a recording
prompt cannot stack on the same detail view or appear repeatedly during a
short session. Only bounded opaque target IDs are stored locally; they are
never emitted as analytics properties by this policy.

### `canShow(String targetId)`

Returns whether the target is eligible without consuming the shared
prompt budget. Unknown or malformed preferences fail closed.

### `_serial(()`

### `claim(String targetId)`

Atomically consumes the shared prompt budget for one visible target.
Calling this after viewport visibility is known makes the resulting
Product Journey Started event a true feedback exposure.

### `recordDecision(String targetId)`

Suppress a target after a successful answer or explicit dismissal. The
bounded list prevents unbounded local growth while retaining recent
decisions.

### `_eligible(SharedPreferences preferences, String targetId, DateTime now, String scope)`

### `_readLastExposure(SharedPreferences preferences, String key)`

### `_readSuppressedTargets(SharedPreferences preferences, String key)`

### `_sample(String targetId)`

### `_scopeKey()`
