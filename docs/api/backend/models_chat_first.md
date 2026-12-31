# `models.chat_first`

<small>`models/chat_first.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/chat_first.py)</small>

Strict contracts for chat-first structured-block and proactive-intent admission.

## class `_StrictModel(BaseModel)` *(internal)*

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`

## class `ChatFirstSubject(_StrictModel)`

- **`kind`** = `Literal['task', 'goal', 'capture', 'cold_start']`
- **`id`** = `StableId`

## class `QuestionOption(_StrictModel)`

- **`option_id`** = `StableId`
- **`label`** = `str`
- **`prepared_answer`** = `str`
- **`defer`** = `bool`

## class `ColdStartSequence(_StrictModel)`

Explicit local-only identity for the fixed sparse cold-start script.

- **`sequence_id`** = `StableId`
- **`step`** = `int`

## class `QuestionCardSpec(_StrictModel)`

- **`type`** = `Literal['questionCard']`
- **`question_id`** = `StableId`
- **`text`** = `str`
- **`subject`** = `ChatFirstSubject`
- **`options`** = `list[QuestionOption]`
- **`cold_start_sequence`** = `ColdStartSequence | None`

### `validate_options(self)`

`@model_validator(mode='after')`

## class `TaskCardSpec(_StrictModel)`

- **`type`** = `Literal['taskCard']`
- **`task_id`** = `StableId`

## class `GoalLinkSpec(_StrictModel)`

- **`type`** = `Literal['goalLink']`
- **`goal_id`** = `StableId`
- **`summary`** = `str`

## class `CaptureLinkSpec(_StrictModel)`

- **`type`** = `Literal['captureLink']`
- **`conversation_id`** = `StableId`
- **`moment_timestamp_ms`** = `int | None`
- **`summary`** = `str`

## class `ConversationLinkActionItemSpec(_StrictModel)`

- **`description`** = `str`
- **`task_id`** = `StableId | None`

## class `ConversationLinkSpec(_StrictModel)`

- **`type`** = `Literal['conversationLink']`
- **`conversation_id`** = `StableId`
- **`summary`** = `str`
- **`recommended_action_items`** = `list[ConversationLinkActionItemSpec]`

## class `MemoryLinkSpec(_StrictModel)`

- **`type`** = `Literal['memoryLink']`
- **`memory_id`** = `StableId`
- **`summary`** = `str`

## class `MemoryReviewItemSpec(_StrictModel)`

One reviewable claim about the owner, as the desktop adapter sends it.

``content`` and ``category`` are permitted to arrive empty: the desktop
adapter forwards whatever the daily-summary block carried, and the client
codec — not this contract — decides an empty row is not worth rendering.
Rejecting the whole card over one blank field would journal nothing at all.

- **`memory_id`** = `StableId`
- **`content`** = `str`
- **`category`** = `str`

## class `MemoryReviewCardSpec(_StrictModel)`

The daily-summary review rows, journaled through the chat-first tool.

``summary_id`` and ``date`` are opaque provenance the card carries back to
its summary; the adapter substitutes an empty string when the source block
had neither, so neither is an identity this contract can constrain.

- **`type`** = `Literal['memoryReviewCard']`
- **`summary_id`** = `str`
- **`date`** = `str`
- **`items`** = `list[MemoryReviewItemSpec]`

## class `ChatFirstBlockValidationRequest(_StrictModel)`

- **`source_surface`** = `Literal['main_chat']`
- **`control_generation`** = `int`
- **`owner_fence`** = `StableId`
- **`run_id`** = `StableId`
- **`attempt_id`** = `StableId`
- **`blocks`** = `list[ChatFirstJournalBlockSpec]`

## class `ChatFirstBlockValidationReceipt(_StrictModel)`

- **`accepted`** = `bool`
- **`code`** = `Literal['accepted', 'capability_unavailable', 'generation_mismatch', 'entity_unavailable', 'invalid_request']`
- **`blocks`** = `list[dict[str, object]]`

## class `ProactiveIntent(_StrictModel)`

A server-side instruction, not a Chat transcript row.

The local desktop kernel is the sole writer of the visible assistant turn.
This record remains deliverable until that kernel has committed and
acknowledged its stable ``intent_id``; cold-start intents make that
explicit as ``pending_kernel_receipt``.

- **`intent_id`** = `StableId`
- **`continuity_key`** = `StableId`
- **`account_generation`** = `int`
- **`source`** = `ProactiveIntentSource`
- **`subject`** = `ChatFirstSubject | None`
- **`blocks`** = `list[ChatFirstBlockSpec]`
- **`delivery_state`** = `ProactiveIntentDeliveryState`
- **`created_at`** = `datetime`
- **`delivered_at`** = `datetime | None`
- **`materialization_receipt_id`** = `StableId | None`
- **`materialization_attempts`** = `int`
- **`last_rejection_code`** = `str | None`
- **`last_rejection_at`** = `datetime | None`
- **`fetch_count`** = `int`
- **`last_fetched_at`** = `datetime | None`
- **`first_deferred_at`** = `datetime | None`
- **`last_deferral_at`** = `datetime | None`
- **`dead_letter_reason`** = `str | None`
- **`requeue_count`** = `int`
- **`cold_start_sequence_terminal_state`** = `ColdStartSequenceTerminalState | None`
- **`cold_start_sequence_terminal_receipt_id`** = `StableId | None`
- **`model_config`** = `ConfigDict(extra='ignore', frozen=True)`

### `unknown_delivery_states_are_terminal_on_read(cls, value)`

`@field_validator('delivery_state', mode='before')` `@classmethod`

### `validate_cold_start_sequence_state(self)`

`@model_validator(mode='after')`

### `consumes_turn_budget(self) -> bool`

`@property`

## class `DeadLetteredProactiveIntent(ProactiveIntent)`

Full terminal record stored outside the rolling reader's collection.

- **`delivery_state`** = `Literal['dead_letter']`
- **`dead_letter_reason`** = `str`

## class `MaterializableProactiveIntent(_StrictModel)`

Wire-safe intent state; terminal dead letters never leave the store.

- **`intent_id`** = `StableId`
- **`continuity_key`** = `StableId`
- **`account_generation`** = `int`
- **`source`** = `ProactiveIntentSource`
- **`subject`** = `ChatFirstSubject | None`
- **`blocks`** = `list[ChatFirstBlockSpec]`
- **`delivery_state`** = `MaterializableProactiveIntentDeliveryState`
- **`created_at`** = `datetime`
- **`delivered_at`** = `datetime | None`
- **`materialization_receipt_id`** = `StableId | None`
- **`materialization_attempts`** = `int`
- **`requeue_count`** = `int`
- **`last_rejection_code`** = `str | None`
- **`last_rejection_at`** = `datetime | None`
- **`fetch_count`** = `int`
- **`last_fetched_at`** = `datetime | None`
- **`dead_letter_reason`** = `str | None`
- **`cold_start_sequence_terminal_state`** = `ColdStartSequenceTerminalState | None`
- **`cold_start_sequence_terminal_receipt_id`** = `StableId | None`

## class `ProactiveBudgetReservation(_StrictModel)`

- **`intent_id`** = `StableId`
- **`expires_at`** = `datetime`

## class `ProactiveBudgetState(_StrictModel)`

Private server accounting for proactive agent turns only.

- **`account_generation`** = `int`
- **`materialized_at`** = `list[datetime]`
- **`reservations`** = `list[ProactiveBudgetReservation]`

## class `ProactiveMaterializationReceipt(_StrictModel)`

Content-free receipt emitted only after the local journal commits.

- **`intent_id`** = `StableId`
- **`receipt_id`** = `StableId`

## class `ProactiveMaterializationRejection(_StrictModel)`

Content-free typed rejection emitted by the local kernel.

- **`intent_id`** = `StableId`
- **`code`** = `str`
- **`message`** = `str | None`

## class `ProactiveMaterializationDeferral(_StrictModel)`

A fetched intent the kernel intentionally left behind a transcript tail.

- **`intent_id`** = `StableId`
- **`code`** = `Literal['tail_question', 'streaming_tail']`

## class `ProactiveMaterializationReceiptOutcome(_StrictModel)`

- **`intent_id`** = `StableId`
- **`outcome`** = `Literal['acknowledged', 'already_terminal', 'missing', 'conflict', 'generation_mismatch']`

## class `ProactiveMaterializationRejectionOutcome(_StrictModel)`

- **`intent_id`** = `StableId`
- **`outcome`** = `Literal['recorded', 'absorbed', 'generation_mismatch', 'malformed', 'missing']`

## class `ColdStartSequenceTerminalReceipt(_StrictModel)`

A durable local-journal acknowledgement that sparse sequencing ended.

- **`sequence_id`** = `StableId`
- **`receipt_id`** = `StableId`
- **`terminal_state`** = `ColdStartSequenceTerminalState`

## class `MaterializePromptsRequest(_StrictModel)`

- **`source_surface`** = `Literal['main_chat']`
- **`control_generation`** = `int`
- **`owner_fence`** = `StableId`
- **`window_foreground`** = `bool`
- **`initial_page_loaded`** = `bool`
- **`receipts`** = `list[ProactiveMaterializationReceipt]`
- **`rejections`** = `list[ProactiveMaterializationRejection]`
- **`deferrals`** = `list[ProactiveMaterializationDeferral]`
- **`cold_start_sequence_terminal_receipts`** = `list[ColdStartSequenceTerminalReceipt]`

### `validate_unique_receipts(self)`

`@model_validator(mode='after')`

## class `MaterializePromptsResponse(_StrictModel)`

- **`intents`** = `list[MaterializableProactiveIntent]`
- **`receipt_outcomes`** = `list[ProactiveMaterializationReceiptOutcome]`
- **`rejection_outcomes`** = `list[ProactiveMaterializationRejectionOutcome]`

### `narrow_internal_intents_for_wire(cls, intents)`

`@field_validator('intents', mode='before')` `@classmethod`

## class `LegacyProactiveIntent(_StrictModel)`

- **`intent_id`** = `StableId`
- **`continuity_key`** = `StableId`
- **`account_generation`** = `int`
- **`source`** = `ProactiveIntentSource`
- **`subject`** = `ChatFirstSubject | None`
- **`blocks`** = `list[LegacyChatFirstBlockSpec]`
- **`delivery_state`** = `MaterializableProactiveIntentDeliveryState`
- **`created_at`** = `datetime`
- **`delivered_at`** = `datetime | None`
- **`materialization_receipt_id`** = `StableId | None`
- **`materialization_attempts`** = `int`
- **`last_rejection_code`** = `str | None`
- **`last_rejection_at`** = `datetime | None`
- **`fetch_count`** = `int`
- **`last_fetched_at`** = `datetime | None`
- **`dead_letter_reason`** = `str | None`
- **`cold_start_sequence_terminal_state`** = `ColdStartSequenceTerminalState | None`
- **`cold_start_sequence_terminal_receipt_id`** = `StableId | None`

## class `LegacyMaterializePromptsResponse(_StrictModel)`

- **`intents`** = `list[LegacyProactiveIntent]`

## class `DeferralCreateRequest(_StrictModel)`

The idempotent server receiver for the kernel-owned deferral outbox.

- **`source_surface`** = `Literal['main_chat']`
- **`control_generation`** = `int`
- **`owner_fence`** = `StableId`
- **`continuity_key`** = `StableId`
- **`subject`** = `ChatFirstSubject`
- **`question`** = `QuestionCardSpec`

### `require_question_subject_match(self)`

`@model_validator(mode='after')`

## class `ProactiveDeferral(_StrictModel)`

Durable, server-side record delivered by the kernel's deferral outbox.

- **`deferral_id`** = `StableId`
- **`continuity_key`** = `StableId`
- **`account_generation`** = `int`
- **`subject`** = `ChatFirstSubject`
- **`question`** = `QuestionCardSpec`
- **`created_at`** = `datetime`
- **`due_at`** = `datetime`
- **`state`** = `Literal['pending', 'released']`
- **`released_intent_id`** = `StableId | None`

## class `DeferralReceipt(_StrictModel)`

- **`deferral_id`** = `StableId`
- **`due_at`** = `datetime`
- **`state`** = `Literal['pending', 'released']`

## Functions

### `stable_block_id(*, uid: str, generation: int, block: ChatFirstJournalBlockSpec) -> str`

Generate an opaque, retry-stable block ID without exposing block text.
