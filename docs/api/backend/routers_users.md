# `routers.users`

<small>`routers/users.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/users.py)</small>

User-account HTTP surface: profile, onboarding, people/contacts, webhooks,
tokens, geolocation, and the account-deletion wipe runner.

The OIDC-posted wipe endpoint is the sole wipe executor in production (startup
rejects inline or incomplete dispatch), so destructive-lifecycle invariants
concentrate here even though most routes are plain users/{uid} CRUD.

**`_SHA256_HEX_RE`** = `re.compile('^[a-f0-9]{64}$')`

**`_BYOK_ALLOWED_PROVIDERS`** = `{'openai', 'anthropic', 'gemini', 'openrouter', 'deepgram'}`

**`_DESKTOP_TIME_ZONE_RECHECK_SECONDS`** = `6 * 60 * 60`

**`_REGENERATE_COOLDOWN_SECONDS`** = `30`

**`ASSISTANT_ANALYSIS_PROMPT_MAX_LENGTH`** = `10000`

**`_AI_PROFILE_REFRESH_STATUS`** = `{'ai_profile_refresh_unavailable': 503, 'ai_profile_refresh_in_progress': 409, 'ai_profile_insufficient_data': 422, 'ai_`


## class `MigrationRequest(BaseModel)`

- **`type`** = `str`
- **`id`** = `str`
- **`target_level`** = `str`

## class `MigrationTargetRequest(BaseModel)`

- **`target_level`** = `str`

## class `BatchMigrationRequest(BaseModel)`

- **`requests`** = `List[MigrationRequest]`

## class `MigrationStatusResponse(BaseModel)`

- **`status`** = `str`
- **`message`** = `Optional[str]`

## class `MigrationRequestsResponse(BaseModel)`

- **`needs_migration`** = `List[Dict[str, Any]]`

## class `UserStatusResponse(BaseModel)`

- **`status`** = `str`
- **`message`** = `Optional[str]`

## class `UserProfileResponse(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`uid`** = `str`
- **`email`** = `Optional[str]`
- **`name`** = `Optional[str]`
- **`time_zone`** = `Optional[str]`
- **`created_at`** = `Optional[datetime]`
- **`motivation`** = `Optional[str]`
- **`use_case`** = `Optional[str]`
- **`job`** = `Optional[str]`
- **`company`** = `Optional[str]`
- **`data_protection_level`** = `Optional[str]`
- **`migration_status`** = `Optional[Dict[str, Any]]`

## class `UserWebhooksStatusResponse(BaseModel)`

- **`audio_bytes`** = `bool`
- **`memory_created`** = `bool`
- **`realtime_transcript`** = `bool`
- **`day_summary`** = `bool`
- **`button_event`** = `bool`

## class `UserWebhookUrlResponse(BaseModel)`

- **`url`** = `Optional[str]`

## class `UserDataExportResponse(BaseModel)`

- **`profile`** = `Dict[str, Any]`
- **`conversations`** = `List[Dict[str, Any]]`
- **`conversation_photo_manifest`** = `List[Dict[str, Any]]`
- **`frame_requests`** = `List[Dict[str, Any]]`
- **`frame_vision_receipts`** = `List[Dict[str, Any]]`
- **`conversation_keyframe_jobs`** = `List[Dict[str, Any]]`
- **`memories`** = `List[Dict[str, Any]]`
- **`memory_review_data`** = `Dict[str, List[Dict[str, Any]]]`
- **`memory_ledger_data`** = `Dict[str, List[Dict[str, Any]]]`
- **`jit_data`** = `Dict[str, List[Dict[str, Any]]]`
- **`people`** = `List[Dict[str, Any]]`
- **`action_items`** = `List[Dict[str, Any]]`
- **`task_data`** = `Dict[str, List[Dict[str, Any]]]`
- **`chat_messages`** = `List[Dict[str, Any]]`
- **`export_complete`** = `Optional[bool]`

## class `StoreRecordingPermissionResponse(BaseModel)`

- **`store_recording_permission`** = `bool`

## class `PrivateCloudSyncResponse(BaseModel)`

- **`private_cloud_sync_enabled`** = `bool`

## class `OnboardingStateResponse(BaseModel)`

- **`completed`** = `bool`
- **`acquisition_source`** = `str`
- **`device_onboarding_completed`** = `bool`

## class `UserLanguageResponse(BaseModel)`

- **`language`** = `Optional[str]`

## class `UserLanguageUpdateResponse(UserStatusResponse)`

- **`single_language_mode`** = `bool`

## class `MemorySummaryRatingResponse(BaseModel)`

- **`has_rating`** = `bool`
- **`rating`** = `Optional[int]`

## class `TrainingDataOptInResponse(BaseModel)`

- **`opted_in`** = `bool`
- **`status`** = `Optional[str]`

## class `DailySummaryTestResponse(UserStatusResponse)`

- **`summary_id`** = `str`
- **`conversations_count`** = `int`

## class `SetUserWebhookUrlRequest(BaseModel)`

- **`url`** = `str`

## class `ButtonEventRequest(BaseModel)`

- **`button_event`** = `Literal['single_tap', 'double_tap', 'long_tap']`
- **`device_id`** = `str`
- **`event_id`** = `uuid.UUID`
- **`timestamp`** = `AwareDatetime`
- **`session_id`** = `Optional[str]`

## class `OnboardingStateUpdate(BaseModel)`

- **`completed`** = `Optional[bool]`
- **`acquisition_source`** = `Optional[str]`
- **`device_onboarding_completed`** = `Optional[bool]`

## class `FollowupQuestionResponse(BaseModel)`

Response for the Joan follow-up question endpoint (a generated prompt).

- **`result`** = `str`

## class `SetUserLanguageRequest(BaseModel)`

- **`language`** = `str`

## class `TranscriptionPreferencesResponse(BaseModel)`

- **`single_language_mode`** = `bool`
- **`vocabulary`** = `List[str]`
- **`language`** = `str`
- **`uses_custom_stt`** = `bool`
- **`custom_stt_since`** = `Optional[datetime]`

## class `TranscriptionPreferencesUpdate(BaseModel)`

- **`single_language_mode`** = `Optional[bool]`
- **`vocabulary`** = `Optional[List[str]]`

## class `BYOKActivateRequest(BaseModel)`

- **`fingerprints`** = `Dict[str, str]`

## class `BYOKActiveResponse(BaseModel)`

- **`active`** = `bool`

## class `PaywallStatusResponse(BaseModel)`

- **`paywalled`** = `bool`

## class `DailySummarySettingsResponse(BaseModel)`

- **`enabled`** = `bool`
- **`hour`** = `int`
- **`depth`** = `DailySummaryDepth`

## class `DailySummarySettingsUpdate(BaseModel)`

- **`enabled`** = `Optional[bool]`
- **`hour`** = `Optional[int]`
- **`depth`** = `Optional[DailySummaryDepth]`

## class `DailySummarySettingsUpdateResponse(UserStatusResponse)`

- **`depth`** = `Optional[DailySummaryDepth]`

## class `TestDailySummaryRequest(BaseModel)`

- **`date`** = `Optional[str]`

## class `DesktopDailyUsageRequest(BaseModel)`

- **`date`** = `str`
- **`timezone`** = `str`
- **`client_device_id`** = `str`
- **`watching_seconds`** = `DesktopUsageSeconds`
- **`listening_seconds`** = `DesktopUsageSeconds`
- **`proactive_cards_shown`** = `DesktopUsageCount`
- **`proactive_cards_acted`** = `DesktopUsageCount`
- **`ptt_turns`** = `DesktopUsageCount`

### `validate_date_format(cls, value: str) -> str`

`@field_validator('date')` `@classmethod`

### `validate_timezone(cls, value: str) -> str`

`@field_validator('timezone')` `@classmethod`

### `validate_client_device_id(cls, value: str) -> str`

`@field_validator('client_device_id')` `@classmethod`

### `validate_date_window(self)`

`@model_validator(mode='after')`

## class `DesktopDailyUsageResponse(BaseModel)`

- **`ok`** = `bool`

## class `CreateDailySummaryRequest(BaseModel)`

- **`date`** = `str`

## class `MentorNotificationSettingsResponse(BaseModel)`

- **`frequency`** = `int`

## class `MentorNotificationSettingsUpdate(BaseModel)`

- **`frequency`** = `int`

## class `LlmUsageFeatureResponse(BaseModel)`

- **`feature`** = `str`
- **`input_tokens`** = `int`
- **`output_tokens`** = `int`
- **`total_tokens`** = `int`
- **`call_count`** = `int`

## class `LlmUsageResponse(BaseModel)`

- **`summary`** = `Dict[str, Any]`
- **`top_features`** = `List[LlmUsageFeatureResponse]`
- **`period_days`** = `int`

## class `LlmUsageRecordResponse(BaseModel)`

- **`status`** = `str`

## class `LlmTotalCostResponse(BaseModel)`

- **`total_cost_usd`** = `float`

## class `UpdateNotificationSettingsRequest(BaseModel)`

- **`enabled`** = `bool | None`
- **`frequency`** = `int | None`

## class `NotificationSettingsResponse(BaseModel)`

- **`enabled`** = `bool`
- **`frequency`** = `int`

## class `SharedAssistantSettings(BaseModel)`

- **`cooldown_interval`** = `int | None`
- **`glow_overlay_enabled`** = `bool | None`
- **`analysis_delay`** = `int | None`
- **`screen_analysis_enabled`** = `bool | None`

## class `FocusAssistantSettings(BaseModel)`

- **`enabled`** = `bool | None`
- **`analysis_prompt`** = `str | None`
- **`cooldown_interval`** = `int | None`
- **`notifications_enabled`** = `bool | None`
- **`excluded_apps`** = `list[str] | None`

## class `TaskAssistantSettings(BaseModel)`

- **`enabled`** = `bool | None`
- **`analysis_prompt`** = `str | None`
- **`extraction_interval`** = `float | None`
- **`min_confidence`** = `float | None`
- **`notifications_enabled`** = `bool | None`
- **`allowed_apps`** = `list[str] | None`
- **`browser_keywords`** = `list[str] | None`

## class `AdviceAssistantSettings(BaseModel)`

- **`enabled`** = `bool | None`
- **`analysis_prompt`** = `str | None`
- **`extraction_interval`** = `float | None`
- **`min_confidence`** = `float | None`
- **`notifications_enabled`** = `bool | None`
- **`excluded_apps`** = `list[str] | None`

## class `MemoryAssistantSettings(BaseModel)`

- **`enabled`** = `bool | None`
- **`analysis_prompt`** = `str | None`
- **`extraction_interval`** = `float | None`
- **`min_confidence`** = `float | None`
- **`notifications_enabled`** = `bool | None`
- **`excluded_apps`** = `list[str] | None`

## class `FloatingBarSettings(BaseModel)`

- **`voice_answers_enabled`** = `bool | None`
- **`elevenlabs_voice_id`** = `str | None`

## class `WebSearchAssistantSettings(BaseModel)`

- **`enabled`** = `bool | None`

## class `UpdateAssistantSettingsRequest(BaseModel)`

- **`shared`** = `SharedAssistantSettings | None`
- **`focus`** = `FocusAssistantSettings | None`
- **`task`** = `TaskAssistantSettings | None`
- **`advice`** = `AdviceAssistantSettings | None`
- **`memory`** = `MemoryAssistantSettings | None`
- **`floating_bar`** = `FloatingBarSettings | None`
- **`web_search`** = `WebSearchAssistantSettings | None`
- **`update_channel`** = `str | None`

## class `AssistantSettingsResponse(UpdateAssistantSettingsRequest)`

- **`model_config`** = `ConfigDict(extra='allow')`

## class `UpdateAIUserProfileRequest(BaseModel)`

- **`profile_text`** = `str | None`
- **`generated_at`** = `Optional[str]`
- **`data_sources_used`** = `int | None`
- **`source`** = `Literal['user_edit', 'exploration'] | None`

## class `AIUserProfileResponse(BaseModel)`

- **`profile_text`** = `str | None`
- **`generated_at`** = `Optional[str]`
- **`data_sources_used`** = `int | None`
- **`source`** = `Optional[str]`
- **`refreshed_at`** = `Optional[str]`

## class `SynthesizeAIUserProfileRequest(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`memories`** = `List[str]`
- **`tasks`** = `List[str]`
- **`goals`** = `List[str]`
- **`conversations`** = `List[str]`
- **`messages`** = `List[str]`
- **`past_profiles`** = `List[str]`

## class `SynthesizeAIUserProfileResponse(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`profile_text`** = `str`
- **`data_sources_used`** = `List[str]`
- **`item_count`** = `int`

## class `RecordLlmUsageBucketRequest(BaseModel)`

- **`input_tokens`** = `int`
- **`output_tokens`** = `int`
- **`cache_read_tokens`** = `int`
- **`cache_write_tokens`** = `int`
- **`total_tokens`** = `int`
- **`cost_usd`** = `float | None`
- **`account`** = `str`

## class `SurfaceStateRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`session_id`** = `str`
- **`surface_open`** = `bool`
- **`foreground`** = `bool`
- **`transcript_visible`** = `bool`

## Functions

### `get_user_profile_endpoint(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/profile', tags=['v1'], response_model=UserProfileResponse)`

Gets the full user profile, including data protection and migration status.

### `async run_account_deletion_wipe(request: Request, task_authentication: AccountDeletionTaskAuthentication = Depends(verify_account_deletion_cloud_tasks_oidc))`

`@router.post('/v1/users/account-deletion-wipes/run', include_in_schema=False)`

### `async run_conversation_batch_purge(request: Request, retry_count: int = Depends(verify_conversation_batch_purge_cloud_tasks_oidc))`

`@router.post('/v1/conversations/deletion-batch-purges/run', include_in_schema=False)`

### `set_user_geolocation(geolocation: GeolocationInput, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/geolocation', tags=['v1'], response_model=UserStatusResponse)`

### `set_user_webhook_endpoint(wtype: WebhookType, data: SetUserWebhookUrlRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/developer/webhook/{wtype}', tags=['v1'], response_model=UserStatusResponse)`

### `get_user_webhook_endpoint(wtype: WebhookType, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/developer/webhook/{wtype}', tags=['v1'], response_model=UserWebhookUrlResponse)`

### `disable_user_webhook_endpoint(wtype: WebhookType, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/developer/webhook/{wtype}/disable', tags=['v1'], response_model=UserStatusResponse)`

### `enable_user_webhook_endpoint(wtype: WebhookType, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/developer/webhook/{wtype}/enable', tags=['v1'], response_model=UserStatusResponse)`

### `async post_developer_button_event(body: ButtonEventRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/developer/button-event', tags=['v1'], response_model=UserStatusResponse)`

App → backend forward of an opt-in hardware button gesture (#11719).

### `get_user_webhooks_status(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/developer/webhooks/status', tags=['v1'], response_model=UserWebhooksStatusResponse)`

### `store_recording_permission(value: bool, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/store-recording-permission', tags=['v1'], response_model=UserStatusResponse)`

### `get_store_recording_permission(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/store-recording-permission', tags=['v1'], response_model=StoreRecordingPermissionResponse)`

### `delete_permission_and_recordings(uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/users/store-recording-permission', tags=['v1'], response_model=UserStatusResponse)`

### `get_onboarding_state(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/onboarding', tags=['v1'], response_model=OnboardingStateResponse)`

Get the user's onboarding state (completed status, acquisition source, etc.).

### `update_onboarding_state(data: OnboardingStateUpdate, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/onboarding', tags=['v1'], response_model=UserStatusResponse)`

Update the user's onboarding state.

### `set_private_cloud_sync(value: bool, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/private-cloud-sync', tags=['v1'], response_model=UserStatusResponse)`

### `get_private_cloud_sync(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/private-cloud-sync', tags=['v1'], response_model=PrivateCloudSyncResponse)`

### `get_or_create_person(data: CreatePerson, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/people', tags=['v1'], response_model=Person)`

Create a new person or return existing one with same name (idempotent by name).

This enables backward compatibility: old apps can call this API and get the
same person that backend already created, preventing duplicates.

### `get_single_person(person_id: str, include_speech_samples: bool = False, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/people/{person_id}', tags=['v1'], response_model=Person)`

### `get_all_people(include_speech_samples: bool = True, include_stats: bool = False, uid: str = Depends(auth.get_current_user_uid), request: Request = None, response: Response = None)`

`@router.get('/v1/users/people', tags=['v1'], response_model=List[Person])`

### `update_person_name(person_id: str, value: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/people/{person_id}/name', tags=['v1'], response_model=UserStatusResponse)`

### `delete_person_endpoint(person_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/users/people/{person_id}', tags=['v1'], status_code=204)`

### `delete_person_speech_sample_endpoint(person_id: str, sample_index: int, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/users/people/{person_id}/speech-samples/{sample_index}', tags=['v1'], response_model=UserStatusResponse)`

Delete a specific speech sample for a person by index.

### `delete_followup_question_endpoint(memory_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/joan/{memory_id}/followup-question', tags=['v1'], response_model=FollowupQuestionResponse)`

### `set_memory_summary_rating(memory_id: str, value: int, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/analytics/memory_summary', tags=['v1'], response_model=UserStatusResponse)`

### `get_memory_summary_rating(memory_id: str)`

`@router.get('/v1/users/analytics/memory_summary', tags=['v1'], response_model=MemorySummaryRatingResponse, dependencies=[Depends(auth.get_current_user_uid)])`

### `set_chat_message_analytics(message_id: str, value: int, reason: str = None, x_app_version: Optional[str] = Header(None, alias='X-App-Version'), x_app_build: Optional[str] = Header(None, alias='X-App-Build'), uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/analytics/chat_message', tags=['v1'], response_model=UserStatusResponse)`

Submit feedback rating for a chat message.

Args:
    message_id: ID of the message being rated
    value: Rating value (1 = thumbs up, -1 = thumbs down, 0 = user cleared)
    reason: Optional reason for thumbs down. Enum keys only.

### `get_available_languages(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/available-languages', tags=['v1'], response_model=AvailableLanguagesResponse)`

Primary-language options for the picker, in render order.

### `get_user_language(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/language', tags=['v1'], response_model=UserLanguageResponse)`

Get the user's preferred language.

### `set_user_language(data: SetUserLanguageRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/language', tags=['v1'], response_model=UserLanguageUpdateResponse)`

Set the user's preferred language (e.g., 'en', 'vi', etc.).

### `get_transcription_preferences_endpoint(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/transcription-preferences', tags=['v1'], response_model=TranscriptionPreferencesResponse)`

Get user's transcription preferences (single language mode, vocabulary).

### `update_transcription_preferences_endpoint(data: TranscriptionPreferencesUpdate, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/transcription-preferences', tags=['v1'], response_model=UserStatusResponse)`

Update user's transcription preferences.

- single_language_mode: If True, uses exact language for higher accuracy but disables translation
- vocabulary: List of custom keywords/terms (max 100) for better transcription accuracy

### `handle_migration_requests(request: Union[MigrationRequest, MigrationTargetRequest], uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/migration/requests', tags=['v1'], response_model=MigrationStatusResponse)`

Handles data migration requests.
- If 'id' and 'type' are present, it migrates a single object.
- Otherwise, it initiates the data migration process for a 'target_level'.

### `get_migration_requests(target_level: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/migration/requests', tags=['v1'], response_model=MigrationRequestsResponse)`

Checks which documents need to be migrated to the target level.

### `handle_batch_migration_requests(batch_request: BatchMigrationRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/migration/batch-requests', tags=['v1'], response_model=MigrationStatusResponse)`

Migrates a batch of data objects to the target protection level.

### `finalize_migration_request(request: MigrationTargetRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/migration/requests/data-protection-level/finalize', tags=['v1'], response_model=MigrationStatusResponse)`

Finalizes the migration by setting the user's global protection level.

### `set_preferred_app_for_user(app_id: str = Query(..., description='The ID of the app to set as preferred'), uid: str = Depends(auth.get_current_user_uid))`

`@router.put('/v1/users/preferences/app', tags=['v1'], response_model=UserStatusResponse)`

Sets the user's preferred app for future processing.

### `clear_preferred_app_for_user(uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/users/preferences/app', tags=['v1'], response_model=UserStatusResponse)`

Clears the user's preferred app: future processing uses Omi's own summary. Idempotent.

### `get_training_data_opt_in_status(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/training-data-opt-in', tags=['v1'], response_model=TrainingDataOptInResponse)`

Get the user's training data opt-in status.

### `set_training_data_opt_in_status(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/training-data-opt-in', tags=['v1'], response_model=UserStatusResponse)`

Opt-in for training data program. User's request will be reviewed.

### `get_location_context_consent(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/location-context-consent', tags=['v1'], response_model=LocationContextConsentResponse)`

Return the current city-context disclosure and active server-side consent state.

### `set_location_context_consent(update: LocationContextConsentUpdate, uid: str = Depends(auth.get_current_user_uid))`

`@router.put('/v1/users/location-context-consent', tags=['v1'], response_model=LocationContextConsentResponse)`

Grant, renew, or revoke city-only location context for interactive chat.

### `get_user_usage_stats_endpoint(uid: str = Depends(auth.get_current_user_uid), period: UsagePeriod = UsagePeriod.TODAY, time_zone: str | None = None)`

`@router.get('/v1/users/me/usage', tags=['v1'], response_model=UserUsageResponse)`

Gets daily and monthly usage stats for the authenticated user.

### `activate_byok_endpoint(data: BYOKActivateRequest, uid: str = Depends(auth.get_current_user_uid_no_byok_validation))`

`@router.post('/v1/users/me/byok-active', tags=['v1'], response_model=BYOKActiveResponse)`

Flip the user onto the BYOK free plan.

The client sends SHA-256 fingerprints of the 4 provider keys so we can
detect rotation without ever seeing the keys. The live keys themselves
travel on every request as headers; they are never persisted.

### `deactivate_byok_endpoint(uid: str = Depends(auth.get_current_user_uid_no_byok_validation))`

`@router.delete('/v1/users/me/byok-active', tags=['v1'], response_model=BYOKActiveResponse)`

Drop the user off the BYOK free plan (keys were cleared client-side).

### `get_user_subscription_endpoint(request: Request, uid: str = Depends(auth.get_current_user_uid_no_byok_validation), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'), x_app_version: Optional[str] = Header(None, alias='X-App-Version'))`

`@router.get('/v1/users/me/subscription', tags=['v1'], response_model=UserSubscriptionResponse)`

Gets the user's subscription plan and usage, plus the one transcription-allowance answer.

### `process_waiting_recordings(uid: str = Depends(auth.get_current_user_uid), idempotency_key: str = Header(..., alias='Idempotency-Key', min_length=8, max_length=128))`

`@router.post('/v1/users/processing-backlog/process', response_model=ProcessingBacklog, tags=['v1'])`

### `get_user_chat_usage_quota(uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.get('/v1/users/me/usage-quota', tags=['users'], response_model=ChatUsageQuota)`

Current-month chat usage for the user, plus their plan's cap.

Used by the desktop app. Mobile uses the subscription endpoint instead.

### `get_user_paywall_status(uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'), platform: Optional[str] = Query(None))`

`@router.get('/v1/users/me/paywall', tags=['users'], response_model=PaywallStatusResponse)`

Released desktop middleware still reads this permanently disabled gate.

### `get_user_trial_status(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/me/trial', tags=['users'], response_model=TrialMetadata)`

Retain the disabled trial's constant metadata for released desktop decoders.

### `get_daily_summary_settings(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/daily-summary-settings', tags=['v1'], response_model=DailySummarySettingsResponse)`

Get user's daily summary notification settings.

Returns:
    - enabled: Whether daily summary notifications are enabled (default: True)
    - hour: Preferred hour in user's local timezone (0-23, default: 22 for 10 PM)
    - depth: Recap detail level (brief by default)

### `update_daily_summary_settings(data: DailySummarySettingsUpdate, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/daily-summary-settings', tags=['v1'], response_model=DailySummarySettingsUpdateResponse)`

Update user's daily summary notification settings.

Parameters:
    - enabled: Enable/disable daily summary notifications
    - hour: Preferred hour in local timezone (0-23).
            Examples: 22 (10 PM), 8 (8 AM), 18 (6 PM)
    - depth: brief, normal, or deep for newly generated recaps

Note: Hour is stored as local time. The system determines when to send
based on the user's timezone and will send the summary at the correct local time

### `test_daily_summary(request: TestDailySummaryRequest = None, uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.post('/v1/users/daily-summary-settings/test', tags=['v1'], response_model=DailySummaryTestResponse)`

Test endpoint to manually trigger daily summary for the authenticated user.
This bypasses the time check and sends a summary immediately.
Optionally accepts a date parameter (YYYY-MM-DD) to generate summary for a specific date.

### `record_desktop_daily_usage(data: DesktopDailyUsageRequest, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'users:desktop_usage_daily')))`

`@router.post('/v1/users/desktop-usage/daily', tags=['v1'], response_model=DesktopDailyUsageResponse)`

### `get_daily_summaries(limit: int = Query(30, ge=1, le=100), offset: int = Query(0, ge=0), uid: str = Depends(auth.get_current_user_uid), request: Request = None)`

`@router.get('/v1/users/daily-summaries', tags=['v1'], response_model=DailySummariesResponse)`

Get list of daily summaries for the authenticated user.
Returns summaries in reverse chronological order.

### `create_user_daily_summary(request: CreateDailySummaryRequest, uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.post('/v1/users/daily-summaries', tags=['v1'], response_model=DailySummaryResponse)`

Generate (or return) a daily summary for a local calendar date.

No FCM token is required and no push is sent — the caller is looking at the
screen. A record already stored for that date is returned without spending
LLM tokens.

### `search_daily_summaries(query: str = Query(..., min_length=1), limit: int = Query(10, ge=1, le=50), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/daily-summaries/search', tags=['v1'], response_model=DailySummariesResponse)`

Search the user's recent daily summaries, newest first.

Case-insensitive substring match: every whitespace-separated term must appear
in the recap's readable text (headline, overview, highlights, action items,
questions, decisions, knowledge nuggets, learned memories, place addresses).
Only the latest 365 summaries are scanned.

### `get_daily_summary(summary_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/daily-summaries/{summary_id}', tags=['v1'], response_model=DailySummaryResponse)`

Get a single daily summary by ID.

### `set_daily_summary_visibility(summary_id: str, value: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/daily-summaries/{summary_id}/visibility', tags=['v1'], response_model=UserStatusResponse)`

Set the visibility of a daily summary. Use value='shared' to make it shareable.

### `delete_daily_summary(summary_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/users/daily-summaries/{summary_id}', tags=['v1'], response_model=UserStatusResponse)`

Delete a daily summary by ID.

### `regenerate_daily_summary(summary_id: str, uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.post('/v1/users/daily-summaries/{summary_id}/regenerate', tags=['v1'], response_model=DailySummaryResponse)`

Re-run summary generation for the date of an existing daily summary and
overwrite the same doc in place. No push notification — the user is
already looking at the page.

### `get_shared_daily_summary(summary_id: str)`

`@router.get('/v1/daily-summaries/{summary_id}/shared', tags=['v1'], response_model=DailySummaryResponse)`

Public endpoint to retrieve a daily summary for sharing. No auth required.

### `get_mentor_notification_settings(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/mentor-notification-settings', tags=['v1'], response_model=MentorNotificationSettingsResponse)`

Get user's mentor notification frequency preference.

Returns:
    - frequency: Notification frequency (0-5)
      - 0 = disabled
      - 1 = ultra selective (least frequent)
      - 3 = balanced (default)
      - 5 = very proactive (most frequent)

### `update_mentor_notification_settings(data: MentorNotificationSettingsUpdate, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/mentor-notification-settings', tags=['v1'], response_model=UserStatusResponse)`

Update user's mentor notification frequency preference.

Parameters:
    - frequency: Notification frequency (0-5)
      - 0 = disabled
      - 1 = ultra selective (least frequent)
      - 3 = balanced (default)
      - 5 = very proactive (most frequent)

### `get_llm_usage(days: int = Query(default=30, ge=1, le=365), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/me/llm-usage', tags=['users'], response_model=LlmUsageResponse)`

Get LLM token usage summary for the current user.

Returns usage breakdown by feature for the specified time period.

### `get_llm_top_features(days: int = Query(default=30, ge=1, le=365), limit: int = Query(default=3, ge=1, le=10), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/me/llm-usage/top-features', tags=['users'], response_model=List[LlmUsageFeatureResponse])`

Get top features by LLM token usage for the current user.

Returns the top N features sorted by total token consumption.

### `export_all_user_data(stream: Annotated[bool, Query(description='Stream the export lazily instead of spooling it server-side before headers. When true, clients MUST verify the body ends with the "export_complete": true completion suffix; a truncated body is a failed export even after HTTP 200.')] = False, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/export', tags=['v1'], responses={200: {'model': UserDataExportResponse}})`

Export all user data for GDPR/CCPA compliance.

### `get_notification_settings(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/notification-settings', tags=['users'], response_model=NotificationSettingsResponse)`

### `update_notification_settings(request: UpdateNotificationSettingsRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/notification-settings', tags=['users'], response_model=NotificationSettingsResponse)`

### `get_assistant_settings(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/assistant-settings', tags=['users'], response_model=AssistantSettingsResponse)`

### `update_assistant_settings(request: UpdateAssistantSettingsRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/assistant-settings', tags=['users'], response_model=AssistantSettingsResponse)`

### `get_ai_profile(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/ai-profile', tags=['users'], response_model=AIUserProfileResponse | None)`

The backend-owned profile. Never blocks on generation; a stale one is refreshed in the background.

### `update_ai_profile(request: UpdateAIUserProfileRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/ai-profile', tags=['users'], response_model=AIUserProfileResponse)`

### `delete_ai_profile(uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/users/ai-profile', tags=['users'], status_code=204)`

Forget the profile; the backend builds a new one on the next refresh trigger.

### `async refresh_ai_profile(uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'users:ai_profile_refresh', fail_closed=True)))`

`@router.post('/v1/users/ai-profile/refresh', tags=['users'], response_model=AIUserProfileResponse)`

Regenerate the profile now from the owner's backend data (Generate Now / Regenerate).

### `async synthesize_ai_profile(body: SynthesizeAIUserProfileRequest, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'users:ai_profile_synthesize')))`

`@router.post('/v1/users/ai-profile/synthesize', tags=['users'], response_model=SynthesizeAIUserProfileResponse)`

Return-only two-stage AI user profile synthesis through the managed memories feature.

Deprecated: kept only for released desktop builds that still generate locally; current
clients use the backend-owned profile (GET/PATCH/DELETE and POST /refresh). Remove once
the minimum supported macOS and Windows builds no longer call it.

Does not write Firestore. Desktop clients send their formatted source lines plus up to
five past profiles (oldest first) instead of carrying the prompts and calling Anthropic
Haiku themselves, then persist through PATCH /v1/users/ai-profile.

### `record_llm_usage_bucket(request: RecordLlmUsageBucketRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/users/me/llm-usage', tags=['users'], response_model=LlmUsageRecordResponse)`

### `get_total_llm_cost(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/me/llm-usage/total', tags=['users'], response_model=LlmTotalCostResponse)`

### `async report_surface_state(body: SurfaceStateRequest, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'users:surface_state', fail_closed=True)))`

`@router.post('/v1/users/client-state', tags=['users'], response_model=UserStatusResponse, response_model_exclude_none=True)`

Explicit expiring human-surface intent; no user-document lookup.

## Internal functions

### `_location_context_consent_response(consent) -> LocationContextConsentResponse`

### `_byok_unlimited_subscription(transcription_seconds: Optional[int] = None, words_transcribed: Optional[int] = None) -> Subscription`

BYOK free plan: unlimited limits, marked with the `byok` feature flag.

LLM-only requests pass the free-tier transcription/words allowances so the
snapshot stays metered where Omi still pays for STT; unlimited stays `None`.

### `_user_subscription_response(uid: str, x_app_platform: Optional[str], x_app_version: Optional[str], already_read: dict[str, Any], plan_identity_version: Optional[str]) -> UserSubscriptionResponse`

Read subscription/usage once, reusing those reads for the allowance.

### `_memories_learned_payload(uid, conversations, start_date_utc, end_date_utc)`

Select the day's review items for a summary about to be generated.

Thin adapter over the shared selection so this route and the scheduled job
cannot drift into two different definitions of "learned today".
