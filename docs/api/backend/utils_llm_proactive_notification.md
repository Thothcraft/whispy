# `utils.llm.proactive_notification`

<small>`utils/llm/proactive_notification.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/proactive_notification.py)</small>

**`GATE_PROMPT_STABLE`** = `"You decide whether {user_name}'s current conversation contains something worth interrupting them about.\n\nToday is {cu`

**`GATE_PROMPT_VOLATILE`** = `'== CURRENT CONVERSATION ==\n{current_conversation}\n\n== RECENT NOTIFICATIONS (do not flag similar topics) ==\n{recent_`

**`GATE_PROMPT`** = `GATE_PROMPT_STABLE + GATE_PROMPT_VOLATILE`

**`GENERATE_PROMPT`** = `"{user_name}'s conversation was flagged as containing something worth a notification.\n\nToday is {current_date}. Treat `

**`CRITIC_PROMPT`** = `'You are the last gate before this notification hits {user_name}\'s phone. Your job is to BLOCK bad notifications. Most `

**`FREQUENCY_TO_BASE_THRESHOLD`** = `{0: None, 1: 0.92, 2: 0.85, 3: 0.78, 4: 0.7, 5: 0.6}`

**`FREQUENCY_GUIDANCE`** = `{1: 'Ultra selective. Only prevent clear mistakes or truly critical insights. 1-3 per day max.', 2: 'Very selective. Onl`

**`MAX_DAILY_NOTIFICATIONS`** = `_resolve_daily_cap()`

**`PROACTIVE_PROMPT_TEMPLATE`** = `'You analyze {user_name}\'s live conversations to find ONE specific, high-value insight they would NOT figure out on the`


## class `RelevanceResult(BaseModel)`

- **`is_relevant`** = `bool`
- **`relevance_score`** = `float`
- **`reasoning`** = `str`
- **`context_summary`** = `str`

## class `NotificationDraft(BaseModel)`

- **`notification_text`** = `str`
- **`reasoning`** = `str`
- **`confidence`** = `float`
- **`category`** = `str`

## class `ValidationResult(BaseModel)`

- **`approved`** = `bool`
- **`reasoning`** = `str`

## class `ProactiveAdvice(BaseModel)`

- **`notification_text`** = `str`
- **`reasoning`** = `str`
- **`confidence`** = `float`
- **`category`** = `str`

## class `ProactiveNotificationResult(BaseModel)`

- **`has_advice`** = `bool`
- **`advice`** = `Optional[ProactiveAdvice]`
- **`context_summary`** = `str`
- **`current_activity`** = `str`

## Functions

### `language_instruction(output_language: str, *, for_critic: bool = False) -> str`

Instruction telling the model to write (or, for the critic, reject if not written in) the
user's language (#5214).

A missing, sentinel or malformed value falls back to English. Only a clean
BCP-47 token enters the prompt, so a user-controlled preference cannot inject
prompt text. English-family codes receive the same explicit pin as other
languages.

### `format_goals(goals: Sequence[Record]) -> str`

### `format_current_conversation(messages: Sequence[Record], user_name: str) -> str`

### `format_recent_notifications(notifications: Sequence[Record]) -> str`

### `gate_cache_supported() -> bool`

True only when the gate request reaches a model on the explicit-cache contract.

That contract (``prompt_cache_options`` plus a ``prompt_cache_breakpoint``
content part) is the GPT-5.6 request shape, and gpt-x-luna keeps it. A BYOK
user's key can reroute this feature to another provider entirely, and a
non-gateway deployment resolves the route from the QoS profile, so both are
checked before a provider-specific field is put on the wire.

### `gate_cache_enabled() -> bool`

### `gate_cache_key(uid: str) -> str`

Per-user routing key for the gate prefix.

Hashed rather than raw: the key is sent to the provider and only has to be
stable per user, not identifying. Versioned so a future prompt edit cannot
collide with prefixes written by the previous wording.

### `build_gate_messages(stable: str, volatile: str, *, cache_enabled: bool) -> list[BaseMessage]`

One user message whose stable half ends on an explicit cache breakpoint.

Two content parts of one message rather than two messages: the model reads
exactly the concatenated text it read before this change, while the provider
gains the boundary it needs to serve a read. Without the breakpoint the whole
prompt is one unbroken block, which is why this feature reports zero cached
tokens today (see utils/llm/prompt_cache).

### `evaluate_relevance(user_name: str, user_facts: str, goals: list[Record], current_messages: list[Record], recent_notifications: list[Record], current_date: Optional[str] = None, uid: Optional[str] = None) -> RelevanceResult`

Cheap first pass: is this conversation worth generating a notification for?

### `generate_notification(user_name: str, user_facts: str, goals: list[Record], past_conversations_str: str, current_messages: list[Record], recent_notifications: list[Record], frequency: int, gate_reasoning: str, output_language: str = 'en', current_date: Optional[str] = None) -> NotificationDraft`

Generate the actual notification text, only called when gate passes.

### `validate_notification(user_name: str, notification_text: str, draft_reasoning: str, current_messages: list[Record], goals: list[Record], output_language: str = 'en', current_date: Optional[str] = None) -> ValidationResult`

Final human-perspective check: would you actually want this on your phone?

### `evaluate_proactive_notification(user_name: str, user_facts: str, goals: list[Record], past_conversations_str: str, current_messages: list[Record], recent_notifications: list[Record], frequency: int, current_date: Optional[str] = None) -> ProactiveNotificationResult`

Legacy single-call evaluation. Kept for eval tests.

## Internal functions

### `_resolve_daily_cap(default: int = 9, minimum: int = 1, maximum: int = 1000) -> int`

Read the daily-cap override, clamped to a sane range.

A non-integer or unset value falls back to the default, and the result is
bounded so a typo cannot silently disable proactive notifications (0/negative)
or remove throttling entirely (an accidental huge value).

### `_str_value(value: object, default: str = '') -> str`
