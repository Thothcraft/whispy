# `database.users`

<small>`database/users.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/users.py)</small>

**`DELETION_WIPE_RUNNING_STALE_AFTER`** = `timedelta(minutes=45)`

**`_DELETION_WIPE_TERMINAL_STATUSES`** = `frozenset({'completed', 'cancelled'})`

**`LOCATION_CONTEXT_CONSENT_TTL`** = `timedelta(days=30)`

**`ONBOARDING_ADMISSION_PATH`** = `'onboarding_admission/current'`

**`ONBOARDING_ADMISSION_TTL`** = `timedelta(minutes=20)`

**`_USER_LANGUAGE_CACHE`** = `CachePolicy(namespace='user_language', version=1, ttl_seconds=300)`

**`_USER_TRANSCRIPTION_PREFS_CACHE`** = `CachePolicy(namespace='user_transcription_prefs', version=1, ttl_seconds=120)`

**`_USER_AI_PROFILE_CACHE`** = `CachePolicy(namespace='user_ai_profile', version=1, ttl_seconds=300)`

**`_PLATFORM_ALIASES`** = `{'macos': 'desktop', 'mac': 'desktop', 'mac os x': 'desktop', 'windows': 'desktop', 'win32': 'desktop', 'desktop': 'desk`

**`BYOK_HEARTBEAT_TTL_SECONDS`** = `7 * 24 * 60 * 60`


## class `DeletionWipeTaskResolution(TypedDict)`

- **`outcome`** = `Literal['resolved', 'missing', 'ambiguous', 'completed', 'not_actionable']`
- **`uid`** = `str | None`
- **`erase_armed`** = `NotRequired[bool]`

## class `DeletionWipeIntent(TypedDict)`

Result of creating or joining an account-deletion wipe authority.

- **`wipe_job_id`** = `str`
- **`dispatch_claimed`** = `bool`

## class `MigrationSuperseded(RuntimeError)`

The requested finalizer no longer matches the active privacy choice.

## Functions

### `record_client_device(uid: str, *, client_device_id: Optional[str], platform: Optional[str], app_version: Optional[str] = None, label: Optional[str] = None) -> None`

Upsert users/{uid}/client_devices/{client_device_id} from request headers.

Throttled via Redis (same 10-minute window as record_user_platform). Fail-open telemetry.

### `record_user_platform(uid: str, raw_platform: Optional[str]) -> None`

Write the user-platform fields from an `X-App-Platform` header value.

Called on every authenticated request. Throttled to one Firestore write
per (uid, coarse_platform) every 10 minutes via Redis so chatty endpoints
don't hot-spot the user doc. Fail-open: any error is logged and swallowed
because this is a telemetry side-effect, not a request-correctness path.

- `signup_platform` is set once via `Firestore.ArrayUnion` semantics:
  we read the doc and only write it if it's not already present.
- `last_active_platform` / `last_active_os` / `last_active_at` are
  overwritten every throttle-window.
- `platforms_used` accumulates via `firestore.ArrayUnion`.

### `is_exists_user(uid: str)`

### `get_user_profile(uid: str) -> dict`

Gets the full user profile document.

### `get_user_store_recording_permission(uid: str)`

### `set_user_store_recording_permission(uid: str, value: bool)`

### `get_meeting_note_screenshots_enabled(uid: str, *, rpc_timeout: Optional[float] = None) -> bool`

Account-level setting gating screen-frame egress admission (contract
§6). Default true — off means the feature does nothing and existing
frames stay hidden (contract §9); ``rpc_timeout`` bounds it to one attempt.

### `set_meeting_note_screenshots_enabled(uid: str, value: bool)`

### `get_user_private_cloud_sync_enabled(uid: str) -> bool`

Check if user has private cloud sync enabled.

### `set_user_private_cloud_sync_enabled(uid: str, value: bool, *, operation_id: str | None = None)`

Enable or disable private cloud sync for a user.

### `set_user_cancellation_feedback(uid: str, reason: str, reason_details: Optional[str] = None)`

### `get_byok_state(uid: str, *, firestore_client: Any | None = None) -> dict`

### `is_byok_active(uid: str, *, firestore_client: Any | None = None) -> bool`

True if user has a live BYOK activation (heartbeat within TTL).

### `set_byok_active(uid: str, fingerprints: dict)`

`@cache_writer('subscription_cache')`

### `clear_byok_active(uid: str)`

`@cache_writer('subscription_cache')`

### `set_user_deletion_feedback(uid: str, reason: Optional[str], reason_details: Optional[str] = None)`

`@cache_writer('deletion_marker_cache')`

Attach deletion feedback to an existing wipe marker. Never creates one.

The feedback fields used to be merge-written before the wipe intent. A failed
intent then left a marker with only feedback fields and no wipe_status, which
blocks sign-in with no restore path. Update-only fails when no marker exists,
so feedback can no longer create a marker. Callers run after the intent write
and treat a failure as best-effort.

### `mark_user_deletion_wipe_running(uid: str, job_id: str | None = None, claim: str | None = None) -> bool | None`

`@cache_writer('deletion_marker_cache')`

Mark a legacy wipe running or bind a protected wipe to its current claim.

### `heartbeat_user_deletion_wipe(uid: str, protected: bool = False) -> bool | None`

`@cache_writer('deletion_marker_cache')`

Refresh a live wipe without resurrecting a failed/completed marker.

### `mark_user_deletion_auth_deleted(uid: str) -> None`

`@cache_writer('deletion_marker_cache')`

Keep retries fenced once Firebase Auth deletion has succeeded.

### `mark_user_deletion_wipe_intent(uid: str) -> DeletionWipeIntent`

`@cache_writer('deletion_marker_cache')`

Create or join the durable account-deletion authority.

New intents become ``pending`` in the same transaction that creates their
opaque job id, eliminating the crash window between intent and admission.
Repeated requests reuse an existing active job id rather than moving a
claimed, running, failed, or completed wipe backwards. ``deleting_auth``
remains a legacy recovery state and is promoted by a retry or reconciler.

### `mark_user_deletion_wipe_started(uid: str, wipe_job_id: str) -> bool`

`@cache_writer('deletion_marker_cache')`

Atomically promote one newly-created wipe intent to queue-pending.

### `mark_user_deletion_wipe_completed(uid: str) -> bool`

`@cache_writer('deletion_marker_cache')`

Complete the wipe only if no provider cleanup remains outstanding.

### `mark_user_deletion_wipe_failed(uid: str)`

`@cache_writer('deletion_marker_cache')`

Mark the background data wipe as failed so a reconciliation worker can retry.

### `record_late_agent_vm_cleanup(uid: str, vm_name: str, zone: str, expected_instance_id: str | None = None) -> bool`

`@cache_writer('deletion_marker_cache')`

Persist a late VM only when an admitted deletion owns its cleanup.

### `get_late_agent_vm_cleanup(uid: str) -> dict[str, str] | None`

Return a late-created VM that must be retried independently of user data.

### `adopt_legacy_late_agent_vm_cleanup(uid: str, vm_name: str, zone: str, expected_instance_id: str) -> bool`

`@cache_writer('deletion_marker_cache')`

CAS-upgrade a pre-instance-ID cleanup record before provider deletion.

### `clear_late_agent_vm_cleanup(uid: str, vm_name: str) -> None`

`@cache_writer('deletion_marker_cache')`

Clear a late-VM retry record only after its matching GCE instance is gone.

### `ensure_deletion_wipe_job_id(uid: str) -> str | None`

`@cache_writer('deletion_marker_cache')`

Backfill an opaque job id for a pre-job-id deletion record.

Records created before the job-scoped payload migration remain recoverable:
the reconciler claims the state first, then atomically assigns an opaque id
before it re-enqueues the task.

### `resolve_deletion_wipe_job_id(wipe_job_id: str) -> DeletionWipeTaskResolution`

Resolve an opaque task id to one canonical deletion job document.

### `mark_user_deletion_billing_failed(uid: str, subscription_id: str | None, error: str) -> bool`

`@cache_writer('deletion_marker_cache')`

Record that account deletion is blocked on Stripe cancellation.

The worker must first verify Firebase Auth still exists. Started wipes may
park here before Auth deletion; a post-Auth or terminal marker stays fenced.

### `cancel_user_deletion_wipe(uid: str)`

`@cache_writer('deletion_marker_cache')`

Cancel a pending deletion-wipe marker.

Called when the Firebase auth deletion fails after the marker was already
persisted. Without this, the reconciliation worker would later wipe the
user's data even though their Firebase account still exists.

### `get_pending_deletion_wipes(limit: int = 100, stale_after: timedelta = timedelta(minutes=10), running_stale_after: timedelta = DELETION_WIPE_RUNNING_STALE_AFTER) -> list[dict]`

Return account_deletions documents whose wipe needs retry.

Returns incomplete grace records whose immediate actions need retry and
due grace records whose window has elapsed, plus ``failed`` records whose
per-attempt backoff has elapsed,
``billing_failed`` records with historical already-gone billing errors,
stale ``pending`` records
(queued more than ``stale_after`` ago), stale ``deleting_auth`` records
(intent written but never transitioned to ``pending`` — usually a crash
after ``auth.delete_account()`` succeeded), stale ``running`` records (worker
started but hasn't finished within ``running_stale_after`` — probably
crashed), and stale ``retrying`` claims (worker probably crashed). Fresh
``pending``, ``deleting_auth``, and ``running`` markers from in-progress
deletions are excluded so the reconciler doesn't double-enqueue a wipe that
is still running.

The caller is responsible for verifying the Firebase auth user is actually
gone before recovering a ``deleting_auth`` record — this function returns
candidates, and ``claim_deletion_wipe`` also age-guards inside a transaction.

All queries are single-field equality filters on ``wipe_status`` to avoid
requiring Firestore composite indexes. Age filtering is done in Python.

### `claim_deletion_wipe(uid: str, stale_after: timedelta = timedelta(minutes=10), running_stale_after: timedelta = DELETION_WIPE_RUNNING_STALE_AFTER) -> str | None`

`@cache_writer('deletion_marker_cache')`

Attempt to claim a pending/failed/stale wipe for re-enqueueing.

Returns the uid if claimed (caller should enqueue the wipe), or ``None`` if
another worker already owns a non-stale claim. This prevents the same wipe
from being re-enqueued concurrently by multiple workers or scheduler runs.

### `claim_deletion_wipe_for_task(uid: str, running_stale_after: timedelta = DELETION_WIPE_RUNNING_STALE_AFTER, *, expected_job_id: str | None = None) -> str`

`@cache_writer('deletion_marker_cache')`

Claim a Cloud Tasks wipe; only a claimed delivery may run the wipe.

### `create_person(uid: str, data: dict)`

### `get_person(uid: str, person_id: str, *, include_dismissed: bool = False)`

Return one owner-scoped person, hiding soft-dismissed records by default.

``include_dismissed`` is reserved for complete-account export paths. Normal
product reads must not make dismissed people or their voice data visible.

### `get_people(uid: str, *, include_dismissed: bool = False, memoize: bool = False)`

### `count_people(uid: str, *, firestore_client: Any = None) -> int`

Server-side count of active people, excluding soft-dismissed profiles like `get_people`.

### `get_person_by_name(uid: str, name: str)`

### `get_people_by_ids(uid: str, person_ids: list[str])`

Fetch people docs by ID using db.get_all().

Note: db.get_all() returns results in arbitrary order (Firestore behavior).
Callers must not assume the result order matches person_ids order.
Dismissed people are returned on purpose: callers resolve IDs already stored on past
segments, and dismissal hides a profile from lists without rewriting that history.

### `update_person(uid: str, person_id: str, name: str, *, expected_chat_state: dict | None = None) -> bool`

Rename a stable person and retain old names as owner-scoped aliases.

### `dismiss_person(uid: str, person_id: str) -> bool`

### `delete_person(uid: str, person_id: str)`

### `add_person_speech_sample(uid: str, person_id: str, sample_path: str, transcript: Optional[str] = None, max_samples: int = 5) -> bool`

Atomically append a sample; return False for a missing person or a full sample list.

### `get_person_speech_samples_count(uid: str, person_id: str) -> int`

Get the count of speech samples for a person.

### `replace_person_speech_profile(uid: str, person_id: str, expected_updated_at, sample_path: str, transcript: str, embedding: list, conversation_id: str, segment_ids: list[str], *, speech_seconds: Optional[float] = None, expected_receipt_generation: Optional[int] = None, enrollment_privacy_version: Optional[int] = None) -> Optional[list[str]]`

Publish verified teaching atomically; None means its source/version fence failed.

### `invalidate_person_speech_profile(uid: str, person_id: str, conversation_id: str, segment_ids: list[str]) -> list[str]`

A corrected teaching label must stop identifying that voice as the old person.

### `remove_person_speech_sample(uid: str, person_id: str, sample_path: str) -> bool`

Remove sample, transcript and pooled vector; False if already absent.

### `set_user_speaker_embedding(uid: str, embedding: list) -> bool`

Store speaker embedding for the user's own voice on their user document.

### `get_user_speaker_embedding(uid: str) -> Optional[list]`

Get the user's own speaker embedding from their user document.

### `set_person_speaker_embedding(uid: str, person_id: str, embedding: list, *, expected_updated_at) -> bool`

Recover a vector only while the sample snapshot that produced it is current.

### `get_person_speaker_embedding(uid: str, person_id: str) -> Optional[list]`

Get speaker embedding for a person.

Args:
    uid: User ID
    person_id: Person ID

Returns:
    List of floats representing the embedding, or None if not found

### `set_person_speech_sample_transcript(uid: str, person_id: str, sample_index: int, transcript: str) -> bool`

Update transcript at a specific index in the speech_sample_transcripts array.

Args:
    uid: User ID
    person_id: Person ID
    sample_index: Index of the sample/transcript to update
    transcript: The transcript text to set

Returns:
    True if updated successfully, False if person not found or index out of bounds

### `update_person_speech_samples_after_migration(uid: str, person_id: str, samples: list, transcripts: list, version: int, speaker_embedding: Optional[list] = None) -> bool`

Replace all samples/transcripts/embedding and set version atomically.
Used after v1 to v2 migration to update all related fields together.

Args:
    uid: User ID
    person_id: Person ID
    samples: List of sample paths (may have dropped invalid samples)
    transcripts: List of transcript strings (parallel array with samples)
    version: Version number to set (typically 2)
    speaker_embedding: Optional new speaker embedding, or None to clear

Returns:
    True if updated successfully, False if person not found

### `clear_person_speaker_embedding(uid: str, person_id: str) -> bool`

Clear speaker embedding for a person.
Used when all samples are dropped during migration.

Args:
    uid: User ID
    person_id: Person ID

Returns:
    True if cleared successfully, False if person not found

### `update_person_speech_samples_version(uid: str, person_id: str, version: int) -> bool`

Update just the speech_samples_version field.

Args:
    uid: User ID
    person_id: Person ID
    version: Version number to set

Returns:
    True if updated successfully, False if person not found

### `delete_user_data(uid: str)`

`@cache_writer('subscription_cache')` `@cache_writer('usage_month_cache')`

### `set_conversation_summary_rating_score(uid: str, conversation_id: str, value: int)`

### `get_conversation_summary_rating_score(conversation_id: str)`

### `get_all_ratings(rating_type: str = 'memory_summary')`

### `set_chat_message_rating_score(uid: str, message_id: str, value: int, reason: str = None, platform: str = None, app_version: str = None, app_build: str = None, notification_kind: str = None, app_id: str = None)`

Store chat message rating/feedback.

Args:
    uid: User ID
    message_id: Message ID being rated
    value: Rating value (1 = thumbs up, -1 = thumbs down, 0 = user cleared the rating)
    reason: Optional enum reason for thumbs down
    platform: 'desktop' or 'mobile' — always written; absence is not a value
    app_version: App version string (e.g. '0.11.276')
    notification_kind: Parsed `notification:<kind>:<uuid>` prefix, when present
    app_id: Message app_id (Mentor vs default), copied so encryption cannot hide it

### `get_stripe_connect_account_id(uid: str)`

### `set_stripe_connect_account_id(uid: str, account_id: str)`

### `set_paypal_payment_details(uid: str, data: dict)`

### `get_paypal_payment_details(uid: str)`

### `set_default_payment_method(uid: str, payment_method_id: str)`

### `get_default_payment_method(uid: str)`

### `get_stripe_customer_id(uid: str) -> Optional[str]`

Get the Stripe customer ID for a user.

Reads through the request-scoped entitlement projection, so a request that already read the
subscription or BYOK state does not pay for a second user-document read.

### `set_stripe_customer_id(uid: str, customer_id: str)`

### `get_user_by_stripe_customer_id(customer_id: str)`

### `update_user_subscription(uid: str, subscription_data: dict)`

`@cache_writer('subscription_cache')`

Updates the user's subscription information, removing dynamic fields before storing.

### `get_data_protection_level(uid: str) -> str`

Get the user's data protection level.

Args:
    uid: User ID

Returns:
    'enhanced' or 'e2ee'. Defaults to 'enhanced'.

### `set_data_protection_level(uid: str, level: str, *, operation_id: str | None = None) -> None`

Set the supported user protection level and erase stale batch state.

### `set_migration_status(uid: str, target_level: str, *, operation_id: str | None = None) -> None`

Set migration status and begin erasing batch state before acknowledging.

### `finalize_migration(uid: str, target_level: str, *, operation_id: str | None = None) -> None`

Set the protection level and remove the migration marker in one commit.

### `get_user_language_preference(uid: str) -> str`

Get the user's preferred language.

Args:
    uid: User ID

Returns:
    Language code (e.g., 'en', 'vi') or empty string if not set

### `set_user_language_preference(uid: str, language: str) -> None`

Set the user's preferred language.

Args:
    uid: User ID
    language: Language code (e.g., 'en', 'vi')

### `get_user_onboarding_state(uid: str) -> dict`

Get the user's onboarding state from Firestore.

### `ensure_backend_onboarding_admission(uid: str, *, firestore_client: Any = None) -> bool`

Issue a short-lived server-owned admission for pending onboarding.

The listen query flag is not an authority.  This marker is written only by
authenticated backend code after reading the durable account state and is
the provenance gate used by the transcript writer.

### `get_backend_onboarding_admission(uid: str, *, firestore_client: Any = None) -> Optional[str]`

Return the active server-owned onboarding session, if one exists.

### `is_backend_onboarding_admitted(uid: str, *, firestore_client: Any = None) -> bool`

Read the server-owned admission without trusting any listen query flag.

### `set_user_onboarding_state(uid: str, onboarding_data: dict, *, firestore_client: Any = None) -> None`

Merge only submitted fields; concurrent updates must not replay stale state.

### `get_user_subscription(uid: str, *, firestore_client: Any | None = None, read_only: bool = False) -> Subscription`

### `get_existing_user_subscription(uid: str, *, firestore_client: Any | None = None) -> Optional[Subscription]`

Gets the user's stored subscription without creating a default record.

### `get_user_training_data_opt_in(uid: str) -> Optional[dict]`

Get user's training data opt-in status.

### `get_user_location_context_consent(uid: str, *, firestore_client: Any | None = None) -> Optional[LocationContextConsent]`

Read the uncached, server-owned city-context consent record fail-closed.

### `set_user_location_context_consent(uid: str, *, enabled: bool, now: datetime | None = None, firestore_client: Any | None = None) -> LocationContextConsent`

Persist the only authority for city-context disclosure and revoke fail-closed.

### `set_user_training_data_opt_in(uid: str, status: str)`

Set user's training data opt-in status. Status can be: pending_review, approved, rejected

### `get_user_valid_subscription(uid: str, *, firestore_client: Any | None = None, provision: bool = True, include_promotions: bool = True) -> Optional[Subscription]`

Gets the user's subscription if it is currently valid for use.

A subscription is considered valid if:
- It's a basic (free) plan with 'active' status.
- It's a paid plan with a 'current_period_end' that has not passed yet.
  This allows users to use the service until the end of the billing period
  they paid for, even after cancelling.

Returns the Subscription object if valid, otherwise None.

``provision=False`` never merge-writes a default Free plan. Desktop-backend
quota must use that mode against the customer Firestore so a miss cannot
stamp ``plan: basic`` onto a paying user.

### `get_task_integrations(uid: str) -> dict`

Get all task integration connections for a user.

Args:
    uid: User ID

Returns:
    Dictionary with app_key as keys and connection details as values

### `get_task_integration(uid: str, app_key: str) -> Optional[dict]`

Get a specific task integration connection.

Args:
    uid: User ID
    app_key: Task integration app key (e.g., 'asana', 'todoist')

Returns:
    Connection details or None if not found

### `set_task_integration(uid: str, app_key: str, data: dict) -> None`

Save or update a task integration connection.

Args:
    uid: User ID
    app_key: Task integration app key (e.g., 'asana', 'todoist')
    data: Connection details to save

### `delete_task_integration(uid: str, app_key: str) -> bool`

Delete a task integration connection.
Also clears default_task_integration if it matches the deleted app.

Args:
    uid: User ID
    app_key: Task integration app key

Returns:
    True if deleted, False if not found

### `get_default_task_integration(uid: str) -> Optional[str]`

Get the user's default task integration app.

Args:
    uid: User ID

Returns:
    App key of default integration or None

### `set_default_task_integration(uid: str, app_key: str) -> None`

Set the user's default task integration app.

Args:
    uid: User ID
    app_key: Task integration app key to set as default

### `get_integration(uid: str, app_key: str) -> Optional[dict]`

Get a specific integration connection.

Args:
    uid: User ID
    app_key: Integration app key (e.g., 'google_calendar', 'whoop')

Returns:
    Connection details or None if not found

### `set_integration(uid: str, app_key: str, data: dict) -> None`

Save or update an integration connection.

Args:
    uid: User ID
    app_key: Integration app key (e.g., 'google_calendar', 'whoop')
    data: Connection details to save

### `delete_integration(uid: str, app_key: str) -> bool`

Delete an integration connection.

Args:
    uid: User ID
    app_key: Integration app key

Returns:
    True if deleted, False if not found

### `get_user_transcription_preferences(uid: str) -> dict`

Get the user's transcription preferences.

Returns:
    dict with 'single_language_mode' (bool), 'vocabulary' (List[str]), and 'language' (str)

### `get_agent_vm(uid: str) -> Optional[dict]`

Get the user's agent VM info from Firestore.

Returns:
    Dict with VM details (ip, auth_token, status, etc.) or None if no VM.

### `set_user_transcription_preferences(uid: str, single_language_mode: bool = None, vocabulary: list = None) -> None`

Set the user's transcription preferences.

Args:
    uid: User ID
    single_language_mode: If True, use exact language instead of multi-language detection
    vocabulary: List of custom keywords/terms for better transcription accuracy

### `set_user_custom_stt_usage(uid: str, uses_custom_stt: bool) -> None`

Persist whether the user is using a custom (third-party) mobile STT provider.

There is no other record that a user is on custom STT — the app only sends a
per-session `custom_stt=enabled` WS param. This stamps it onto the user doc so
custom-STT users are queryable/meterable (see #7690).

- `transcription_preferences.uses_custom_stt`: current state (bool).
- `transcription_preferences.custom_stt_since`: when the current custom-STT
  streak began (set on the off->on transition; cleared when turned off).

Callers should only invoke this when the value actually changes, so the
`_since` timestamp is not overwritten on every session and writes stay rare.

### `get_notification_settings(uid: str) -> dict`

Return notification settings with Swift-compatible field names.

Firestore stores ``notifications_enabled`` / ``notification_frequency`` on
the user doc.  The Swift ``NotificationSettingsResponse`` decodes
``enabled`` / ``frequency``, so we map to the wire names here.

### `update_notification_settings(uid: str, enabled: bool = None, frequency: int = None) -> dict`

### `get_assistant_settings(uid: str) -> dict`

Read assistant settings for the API response.

Injects top-level ``update_channel`` into the response dict (it lives
outside ``assistant_settings`` in Firestore but the API returns it together).

### `update_assistant_settings(uid: str, settings: dict) -> dict`

Deep-merge partial settings into existing assistant_settings.

The Swift client sends tiny partial updates (e.g. {"focus": {"enabled": true}})
on every toggle.  A naive overwrite would erase sibling sections.

``update_channel`` is a special case — it lives as a top-level field on the
user doc (not inside assistant_settings), matching Rust backend behavior.

### `get_ai_user_profile(uid: str) -> Optional[dict]`

### `get_ai_user_profile_fresh(uid: str) -> Optional[dict]`

Uncached read for read-modify-write and refresh cadence decisions.

### `update_ai_user_profile(uid: str, profile_text: str = None, generated_at = None, data_sources_used: int = None, source: Optional[str] = None) -> dict`

Update AI user profile.  Only writes non-None fields (partial update).

``source`` records who wrote the text (``user_edit``/``exploration`` from clients);
a legacy PATCH without one is recorded as ``client``.

### `write_ai_user_profile_if_unchanged(uid: str, expected_text: str, profile: dict) -> bool`

Replace the generated profile only if the stored text is still the synthesis input.

A user edit or delete that lands while the model runs wins; returns False then.

### `delete_ai_user_profile(uid: str) -> None`

## Internal functions

### `_normalize_platform(raw: Optional[str]) -> tuple[Optional[str], Optional[str]]`

Return (coarse_platform, os_value) for a raw `X-App-Platform` header.

`coarse_platform` is one of 'desktop' / 'mobile' (None if unrecognized).
`os_value` is the normalized OS string preserved for drill-down.

### `_set_byok_active_transaction(transaction, user_ref, fingerprints: dict)`

`@transactional`

### `_heartbeat_user_deletion_wipe_txn(transaction, doc_ref, protected: bool = False) -> bool | None`

`@transactional`

### `_mark_user_deletion_wipe_intent_txn(transaction, doc_ref, wipe_job_id: str) -> DeletionWipeIntent`

`@transactional`

### `_mark_user_deletion_wipe_started_txn(transaction, doc_ref, wipe_job_id: str) -> bool`

`@transactional`

Promote a newly-created intent to pending exactly once.

The status and opaque job id are checked in the same transaction as the
write. This fences a retry/repeated request from moving an already claimed,
running, failed, or completed wipe backwards before it can enqueue again.

### `_ensure_deletion_wipe_job_id_txn(transaction, doc_ref, generated_job_id: str) -> str | None`

`@transactional`

### `_mark_user_deletion_billing_failed_txn(transaction, doc_ref, uid: str, subscription_id: str | None, error: str, *, operation_id: str)`

`@transactional`

### `_claim_deletion_wipe_txn(transaction, doc_ref, stale_after: timedelta, running_stale_after: timedelta, *, operation_id: str) -> str | None`

`@transactional`

Atomically claim a wipe for re-enqueueing inside a Firestore transaction.

Transitions ``wipe_status`` from ``failed``, already-gone ``billing_failed``,
stale ``pending``, stale
``deleting_auth`` (auth user verified gone by caller), stale ``running``
(worker crashed mid-execution), or stale ``retrying`` to ``retrying`` so
concurrent workers cannot re-enqueue the same wipe. Fresh ``pending``,
``deleting_auth``, and ``running`` markers (recently written by an
in-progress deletion) are left untouched to avoid wiping data before
Firebase auth deletion succeeds or interrupting a live worker. ``retrying``
claims that are not yet stale are also refused (another worker owns them).

### `_claim_deletion_wipe_task_txn(transaction, doc_ref, running_stale_after: timedelta, *, operation_id: str, expected_job_id: str | None = None) -> str`

`@transactional`

Claim a Cloud Tasks delivery before running an account-deletion wipe.

The claim intentionally stays in ``retrying`` until the cleanup worker
starts and ``background_wipe_user_data`` marks it ``running``. If the HTTP
request is cancelled while waiting for a cleanup thread, a later delivery can
retry without waiting for the long running-stale lease.

### `_replace_speech_profile_transaction(transaction, person_ref, expected_updated_at, profile, user_ref = None, source = None, enrollment_privacy_version = None)`

`@transactional`

### `_invalidate_speech_profile_transaction(transaction, person_ref, conversation_id, segment_ids)`

`@transactional`

### `_remove_sample_transaction(transaction, person_ref, sample_path: str) -> bool`

`@transactional`

Atomically remove a sample and its aligned transcript.

### `_set_protection_and_purge(uid: str, patch: dict, operation_id: str | None) -> None`

### `_s4_subscription_read(uid: str, variant: str, fetch) -> Subscription`

### `_s4_get_user_subscription_uncached(uid: str, *, firestore_client: Any | None = None, read_only: bool = False) -> Subscription`

Get a subscription; read_only suppresses default creation and legacy migration.

### `_get_raw_assistant_settings(uid: str) -> dict`

Read only the assistant_settings sub-map (without update_channel injection).

### `_get_ai_user_profile_from_firestore(uid: str) -> Optional[dict]`

### `_write_ai_user_profile_if_unchanged_txn(transaction, user_ref, expected_text: str, profile: dict) -> bool`

`@transactional`
