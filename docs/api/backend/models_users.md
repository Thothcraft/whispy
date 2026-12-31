# `models.users`

<small>`models/users.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/users.py)</small>

**`LOCATION_CONTEXT_PURPOSE`** = `'chat_city_context'`

**`LOCATION_CONTEXT_DISCLOSED_PROVIDERS`** = `('Google Maps', 'the configured AI chat provider')`


## class `WebhookType(str, Enum)`

- **`audio_bytes`** = `'audio_bytes'`
- **`audio_bytes_websocket`** = `'audio_bytes_websocket'`
- **`realtime_transcript`** = `'realtime_transcript'`
- **`memory_created`** = `('memory_created',)`
- **`day_summary`** = `'day_summary'`
- **`button_event`** = `'button_event'`

## class `LocationContextConsentStatus(str, Enum)`

- **`granted`** = `'granted'`
- **`revoked`** = `'revoked'`

## class `LocationContextConsent(BaseModel)`

Server-owned authorization for city-only context in interactive chat.

- **`status`** = `LocationContextConsentStatus`
- **`purpose`** = `str`
- **`disclosed_providers`** = `tuple[str, str]`
- **`granted_at`** = `datetime`
- **`expires_at`** = `datetime`
- **`revoked_at`** = `Optional[datetime]`

### `is_active(self, now: Optional[datetime] = None) -> bool`

## class `LocationContextConsentUpdate(BaseModel)`

- **`enabled`** = `bool`
- **`disclosure_accepted`** = `bool`

## class `LocationContextConsentResponse(BaseModel)`

- **`enabled`** = `bool`
- **`purpose`** = `str`
- **`disclosed_providers`** = `tuple[str, str]`
- **`expires_at`** = `Optional[datetime]`

## class `SubscriptionStatus(str, Enum)`

- **`active`** = `'active'`
- **`inactive`** = `'inactive'`

## class `PlanLimits(BaseModel)`

- **`transcription_seconds`** = `Optional[int]`
- **`words_transcribed`** = `Optional[int]`
- **`insights_gained`** = `Optional[int]`
- **`chat_questions_per_month`** = `Optional[int]`
- **`chat_cost_usd_per_month`** = `Optional[float]`

## class `ChatQuotaUnit(str, Enum)`

- **`questions`** = `'questions'`
- **`cost_usd`** = `'cost_usd'`

## class `ChatUsageQuota(BaseModel)`

- **`chat_at_cap`** = `ChatAtCap | None`
- **`uses_shared_budget`** = `bool`
- **`plan`** = `str`
- **`plan_type`** = `str`
- **`unit`** = `ChatQuotaUnit`
- **`used`** = `float`
- **`limit`** = `Optional[float]`
- **`percent`** = `float`
- **`allowed`** = `bool`
- **`reset_at`** = `Optional[int]`
- **`is_overage_plan`** = `bool`

**Internal methods**

### `_omit_inactive_shared_budget(self, handler)`

`@model_serializer(mode='wrap')`

## class `Subscription(BaseModel)`

- **`plan`** = `PlanType`
- **`status`** = `SubscriptionStatus`
- **`current_period_end`** = `Optional[int]`
- **`current_period_start`** = `Optional[int]`
- **`stripe_subscription_id`** = `Optional[str]`
- **`current_price_id`** = `Optional[str]`
- **`features`** = `List[str]`
- **`cancel_at_period_end`** = `bool`
- **`limits`** = `PlanLimits`
- **`deprecated`** = `bool`
- **`deprecation_message`** = `Optional[str]`

## class `PricingOption(BaseModel)`

- **`id`** = `str`
- **`title`** = `str`
- **`description`** = `Optional[str]`
- **`price_string`** = `str`

## class `SubscriptionPlan(BaseModel)`

- **`id`** = `str`
- **`title`** = `str`
- **`subtitle`** = `Optional[str]`
- **`description`** = `Optional[str]`
- **`eyebrow`** = `Optional[str]`
- **`features`** = `List[str]`
- **`prices`** = `List[PricingOption]`
- **`legacy`** = `bool`

## class `TrialMetadata(BaseModel)`

Structured trial state for desktop clients to render countdown UI.

- **`trial_started_at`** = `Optional[int]`
- **`trial_ends_at`** = `Optional[int]`
- **`trial_remaining_seconds`** = `int`
- **`trial_expired`** = `bool`
- **`trial_duration_seconds`** = `int`
- **`trial_features`** = `List[str]`
- **`plan_after_trial`** = `str`

## class `PhoneCallQuota(BaseModel)`

Phone call feature access + remaining-quota snapshot for the client.

- **`has_access`** = `bool`
- **`is_paid`** = `bool`
- **`monthly_limit`** = `Optional[int]`
- **`monthly_used`** = `int`
- **`remaining`** = `Optional[int]`
- **`max_duration_seconds`** = `Optional[int]`
- **`allowed_countries`** = `List[str]`
- **`reset_at`** = `Optional[int]`

## class `TranscriptionAllowanceSnapshot(BaseModel)`

The one server answer to which STT mode the client should open (local-models free tier, S16).

``mode``: ``managed`` (Omi-billed socket), ``on_device`` (the plan's managed
minutes are spent; the local engine is free on every plan), ``blocked``
(no transcription access). ``remaining_seconds`` is null when unlimited.

- **`mode`** = `str`
- **`remaining_seconds`** = `Optional[int]`
- **`reason`** = `str`

## class `HeldAudioRecording(BaseModel)`

One recording the server is keeping until reset or upgrade. No audio bytes.

- **`id`** = `str`
- **`started_at`** = `int`
- **`seconds`** = `int`

## class `HeldAudioSummary(BaseModel)`

Additive held-audio totals. Absent until funded-STT dispatch enforcement is holding audio.

``count`` is the exact number of holds, including ones past the newest page.
``recordings`` is that page, newest first.

- **`seconds`** = `int`
- **`reset_at`** = `int`
- **`retain_live`** = `bool`
- **`state`** = `Literal['paused', 'recovering']`
- **`count`** = `int`
- **`recordings`** = `List[HeldAudioRecording]`

## class `ProcessingBacklog(BaseModel)`

- **`state`** = `Literal['capped', 'waiting_choice', 'processing', 'none']`
- **`budget_exhausted`** = `bool`
- **`held_audio_count`** = `int`
- **`held_audio_seconds`** = `int`
- **`deferred_conversations`** = `int`
- **`deferred_seconds`** = `int`
- **`estimated_units`** = `float`
- **`estimated_hours`** = `float`
- **`estimated_percent`** = `float`
- **`remaining_units`** = `Optional[float]`
- **`exceeds_remaining`** = `bool`

## class `PaymentIssueMonthlySwitch(BaseModel)`

The plan's catalog monthly price, charged today by POST /v1/payments/payment-issue/monthly-switch.

Amounts are minor units of ``currency``. ``yearly_amount`` is the unpaid yearly charge the switch voids.

- **`price_id`** = `str`
- **`amount`** = `int`
- **`currency`** = `str`
- **`yearly_amount`** = `int`

## class `PaymentIssue(BaseModel)`

A paid plan whose renewal charge failed and can still be paid.

Set only while the stored Stripe subscription is past_due or unpaid with an
open invoice. The fix is a Stripe-hosted page the client opens through
POST /v1/payments/customer-portal; this response carries no payment URL.

- **`status`** = `Literal['past_due', 'unpaid']`
- **`plan`** = `PlanType`
- **`monthly_switch`** = `Optional[PaymentIssueMonthlySwitch]`

### `serialize_optional_monthly_switch(self, handler)`

`@model_serializer(mode='wrap')`

## class `UserSubscriptionResponse(BaseModel)`

- **`subscription`** = `Subscription`
- **`transcription_seconds_used`** = `int`
- **`transcription_seconds_limit`** = `int`
- **`words_transcribed_used`** = `int`
- **`words_transcribed_limit`** = `int`
- **`insights_gained_used`** = `int`
- **`insights_gained_limit`** = `int`
- **`available_plans`** = `List[SubscriptionPlan]`
- **`show_subscription_ui`** = `bool`
- **`trial_eligible`** = `bool`
- **`chat_quota_used`** = `float`
- **`chat_quota_unit`** = `Optional[ChatQuotaUnit]`
- **`chat_quota_percent`** = `float`
- **`chat_quota_allowed`** = `bool`
- **`chat_quota_reset_at`** = `Optional[int]`
- **`phone_call_quota`** = `Optional[PhoneCallQuota]`
- **`desktop_grandfather_until`** = `Optional[int]`
- **`transcription_allowance`** = `Optional[TranscriptionAllowanceSnapshot]`
- **`held_audio`** = `Optional[HeldAudioSummary]`
- **`processing_backlog`** = `Optional[ProcessingBacklog]`
- **`cloud_screen_vectors`** = `Optional[bool]`
- **`payment_issue`** = `Optional[PaymentIssue]`

### `serialize_optional_held_audio(self, handler)`

`@model_serializer(mode='wrap')`

## class `AvailableLanguage(BaseModel)`

- **`code`** = `str`
- **`name`** = `str`

## class `AvailableLanguagesResponse(BaseModel)`

- **`languages`** = `List[AvailableLanguage]`

## Functions

### `webhook_url_from_setting(wtype: WebhookType | str, value: Optional[str]) -> str`

The endpoint a stored webhook setting points at, or '' when none is configured.

audio_bytes stores '<url>,<seconds>', so clearing only the URL leaves a ',5' setting
that is not an empty string yet has nowhere to deliver to. Every caller deciding
whether a webhook is configured must read the setting through here.
