# `utils.subscription`

<small>`utils/subscription.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/subscription.py)</small>

Plan entitlement policy: trial paywall, desktop access tiers, per-platform
plan visibility, grandfathering, and the wire plan shapes clients decode.

Plan definitions come only from config.plan_catalog (generated from
config/plan_catalog.json; runtime never reads the JSON), and legacy-client
adaptation keeps released apps decoding the catalog as it evolves
(.github/agent-docs/plan-source-of-truth.md).

**`DESKTOP_ACCESS_TIER_FREE`** = `'desktop_free'`

**`DESKTOP_ACCESS_TIER_FULL`** = `'desktop_full'`

**`DESKTOP_ACCESS_TIER_ARCHITECT`** = `'desktop_architect'`

**`NEO_DESKTOP_GRANDFATHER_CUTOFF`** = `int(os.getenv('NEO_DESKTOP_GRANDFATHER_CUTOFF', '1779748479'))`

**`TRIAL_LENGTH_SECONDS`** = `3 * 24 * 60 * 60`

**`DESKTOP_PLATFORMS`** = `{'macos', 'windows'}`

**`DESKTOP_CHAT_BYOK_PROVIDER`** = `'anthropic'`

**`_MOBILE_PLATFORM_TOKENS`** = `{'ios', 'android'}`

**`WEB_PLATFORMS`** = `{'web'}`

**`NEW_BUYER_SINGLE_PLAN_ENV`** = `'NEW_BUYER_SINGLE_PLAN_ENABLED'`

**`_NEW_BUYER_SINGLE_PLAN_OFF_VALUES`** = `('false', '0', 'off', 'no')`

**`NEW_PLANS_MIN_DESKTOP_VERSION`** = `os.getenv('NEW_PLANS_MIN_DESKTOP_VERSION', '0.11.324')`

**`NEW_PLANS_MIN_WINDOWS_VERSION`** = `os.getenv('NEW_PLANS_MIN_WINDOWS_VERSION', '0.0.0')`

**`NEW_PLANS_MIN_MOBILE_VERSION`** = `os.getenv('NEW_PLANS_MIN_MOBILE_VERSION', '1.0.530')`

**`_NEW_PLANS_MIN_DESKTOP_VERSION_BY_PLATFORM`** = `{'macos': NEW_PLANS_MIN_DESKTOP_VERSION, 'windows': NEW_PLANS_MIN_WINDOWS_VERSION}`

**`BASIC_TIER_WORDS_TRANSCRIBED_LIMIT_PER_MONTH`** = `_catalog_or_legacy_basic_limit('words_transcribed')`

**`BASIC_TIER_INSIGHTS_GAINED_LIMIT_PER_MONTH`** = `_catalog_or_legacy_basic_limit('insights_gained')`

**`RELEASE_PROBE_UID`** = `'omi-release-probe'`

**`FREE_CHAT_QUESTIONS_PER_MONTH`** = `_effective_chat_limit(PlanType.basic)`

**`NEO_CHAT_QUESTIONS_PER_MONTH`** = `_effective_chat_limit(PlanType.unlimited)`

**`OPERATOR_CHAT_QUESTIONS_PER_MONTH`** = `_effective_chat_limit(PlanType.operator)`

**`ARCHITECT_CHAT_COST_USD_PER_MONTH`** = `None if _architect_chat_cents is None else _architect_chat_cents / 100.0`

**`PLUS_TIER_MONTHLY_SECONDS_LIMIT`** = `_effective_plan_limit(PlanType.plus, 'transcription')`

**`PLUS_TIER_MINUTES_LIMIT_PER_MONTH`** = `None if PLUS_TIER_MONTHLY_SECONDS_LIMIT is None else PLUS_TIER_MONTHLY_SECONDS_LIMIT // 60`

**`PLUS_CHAT_QUESTIONS_PER_MONTH`** = `_effective_chat_limit(PlanType.plus)`

**`UNLIMITED_V2_CHAT_QUESTIONS_PER_MONTH`** = `_effective_chat_limit(PlanType.unlimited_v2)`

**`TRIAL_FEATURES`** = `['unlimited_listening', 'unlimited_transcription', 'unlimited_memories', 'unlimited_insights', f'{_effective_chat_limit(`

**`NEW_BUYER_SINGLE_PLAN_ERROR`** = `'Omi Pro is the only plan available for new subscriptions. Existing subscribers keep their current plan.'`

**`NEW_BUYER_CHECKOUT_REJECT_REASONS`** = `('non_omi_pro_price',)`

**`NEW_BUYER_CHECKOUT_REJECT_PLANS`** = `tuple(sorted({plan.value for plan in PlanType} | {'unknown'}))`

**`TRANSCRIPTION_MODE_MANAGED`** = `'managed'`

**`TRANSCRIPTION_MODE_ON_DEVICE`** = `'on_device'`

**`TRANSCRIPTION_MODE_BLOCKED`** = `'blocked'`

**`TRANSCRIPTION_ALLOWANCE_TRANSIENT_REASONS`** = `frozenset({'allowance_unavailable', 'usage_invalid'})`

**`CONVERSATION_PROCESSING_MODE_ALLOWED`** = `'allowed'`

**`CONVERSATION_PROCESSING_MODE_SKIPPED`** = `'skipped'`

**`PROCESSING_PAST_CAP_ENV`** = `'CONVERSATION_PROCESSING_PAST_CAP_ENABLED'`

**`PROCESSING_PAST_CAP_REASON`** = `'plan_allowance_exhausted_kept_on'`


## class `ConversationProcessingAllowance`

The one answer to "may Omi run paid structuring/summary/memory right now?".

Independent of managed-STT credits. Custom-STT users skip
:func:`has_transcription_credits` at listen connect; they still hit this
gate before Omi-paid post-processing (#7690). ``remaining_seconds`` is
``None`` when the processing budget is unlimited (unlimited plans, LLM
BYOK, reviewers).

Decorators: `dataclass(frozen=True)`

- **`mode`** = `str`
- **`remaining_seconds`** = `Optional[int]`
- **`reason`** = `str`

### `allowed(self) -> bool`

`@property`

## Functions

### `plan_grants_desktop(plan: PlanType, subscription: Optional[Subscription] = None) -> bool`

True iff this plan unlocks the desktop (macOS) app for this subscriber.

Operator and Architect always grant desktop. Neo grants desktop only under
the legacy grandfather: when the subscription's current_period_start is
before NEO_DESKTOP_GRANDFATHER_CUTOFF (or is None — existing pre-deploy
subs without the field set are treated as legacy until their next webhook
populates the field).

### `effective_desktop_access_tier(plan: PlanType, subscription: Optional[Subscription] = None) -> str`

Return the usable Desktop tier for a subscription.

Free is the minimum Desktop tier. A Neo (``unlimited``) subscriber who is
not in the full-Desktop grandfather period therefore receives
``desktop_free`` rather than no Desktop access. Operator and grandfathered
Neo receive ``desktop_full``; Architect receives its separate premium tier.

### `neo_grandfather_until(subscription: Optional[Subscription]) -> Optional[int]`

If the subscriber is currently grandfathered onto Neo desktop, return
the unix-seconds timestamp when that access ends (their current period end).
Otherwise None. Used by the API response so the desktop client can render a
"Neo desktop access ends on <date>" notice.

### `async grants_cloud_screen_vectors(uid: str) -> bool`

Return established capability; unknown authority requires a batch retry.

### `clear_cloud_screen_vector_entitlement_cache(uid: str) -> None`

### `should_defer_desktop_processing(uid: str) -> bool`

True for Desktop users on the Free effective tier without active BYOK.

Free and non-grandfathered Neo users store a raw transcript on capture and
defer expensive LLM enrichment until the first open. This cost policy must
not be interpreted as a no-Desktop-access policy.

Operator / Architect (desktop-entitled) and BYOK users (who pay their own LLM bill) are
processed normally. The caller restricts this to `source == desktop`. Fails safe to False
(process normally) on any error so a Firestore blip never silently strips a paid user's
summaries.

### `request_has_llm_byok_key() -> bool`

True when request carries validated LLM BYOK keys matching active enrollment.

### `request_has_byok_provider(provider: str) -> bool`

Whether the request carries a validated key for this exact provider.

### `get_trial_metadata(uid: str) -> TrialMetadata`

Retain the disabled trial's constant wire payload for released desktop clients.

### `is_paid_plan(plan: PlanType) -> bool`

### `get_paid_plan_definitions() -> List[Dict[str, Any]]`

All plan definitions.

Unlimited is kept as legacy so existing subscribers keep their access
and Stripe webhooks still resolve, but it's filtered out of the "new user"
purchase catalog via `filter_plans_for_user`.

### `new_buyer_single_plan_enabled() -> bool`

Kill switch for the new-buyer single-plan catalog. On unless set off.

Omi Pro (`unlimited_v2`) is the only plan sold, on every platform
(2026-10-26: Plus, Pro/Operator, Architect and Neo are retired; a current
subscriber still sees and manages their own retired plan). Setting
NEW_BUYER_SINGLE_PLAN_ENABLED to false/0/off/no restores the per-platform
catalog.

### `is_desktop_platform(platform: Optional[str]) -> bool`

True for the X-App-Platform values desktop plan rules key off.

Anything that is not a real platform string (missing header, FastAPI's
Header default under direct invocation) is not desktop.

### `new_buyer_single_plan_applies(current_plan: PlanType) -> bool`

True when a caller with no current paid subscription gets only Omi Pro.

Applies on every platform, desktop included: Omi Pro grants full desktop.

### `retired_plan_change_error(current_plan: PlanType, target_plan: PlanType) -> Optional[str]`

Error text when a plan change targets a retired plan, else None.

Omi Pro is the only plan sold. A subscriber on a retired plan may switch
interval within it or move to Omi Pro, never onto another retired plan.

### `desktop_to_consumer_plan_change_error(current_plan: PlanType, target_plan: PlanType) -> Optional[str]`

Error text if a desktop-entitled plan would be swapped onto a consumer tier.

Operator and Architect are manage-only from mobile: cancel or wait out the
period. Immediate proration onto Plus / Unlimited / Neo strips desktop.
Same-family desktop changes (Operator ↔ Architect) stay allowed for the
desktop and web storefronts. Do not add a "user confirmed in the app"
exception — confirmation is not this boundary. See .github/agent-docs/plan-catalog.md.

### `filter_plans_for_user(definitions: List[Dict[str, Any]], current_plan: PlanType, platform: Optional[str] = None) -> List[Dict[str, Any]]`

Drop legacy / platform-hidden plans from the purchase catalog.

Locked audience rules (.github/agent-docs/plan-catalog.md) — do not re-widen:

1. Neo (`unlimited`) is shown only when `current_plan` is already Neo
   (active or cancel-at-period-end). Never gate it on "has ever paid".
2. On mobile, Operator / Architect are manage-only: return *only* the
   current desktop plan so cheaper mobile tiers cannot be purchased
   from the phone. Desktop and web keep selling both.
3. Fully churned ex-Neo users are `basic` and receive Plus + Unlimited,
   the replacement catalog, not the deprecated Neo SKU.
4. While NEW_BUYER_SINGLE_PLAN_ENABLED is on (default), Omi Pro
   (`unlimited_v2`) is the only plan sold on every platform. A subscriber
   on a retired plan also sees their own plan so they can manage it. The
   rules above apply only when the kill switch restores the old catalog.

### `should_show_new_plans(platform: Optional[str], app_version: Optional[str]) -> bool`

True iff this caller's client understands the Operator + Architect plan shape.

Desktop (macOS / Windows): any build at or above the platform's minimum
qualifies; a missing or unparseable version defaults to the new catalog
(macOS shipped it long ago, Windows is pre-release).
Mobile (android/ios): any build at or above NEW_PLANS_MIN_MOBILE_VERSION
qualifies; a missing or unparseable version defaults to the legacy catalog
(old mobile builds crash on the operator enum).
Web: always the new catalog (it's an always-latest client, version-agnostic).
Unknown platform: legacy catalog.

### `wire_plan_for_client(plan: PlanType, platform: Optional[str], app_version: Optional[str], plan_identity_version: Optional[str] = None) -> PlanType`

Remap labels for old decoders; entitlement/limits use the true plan.

### `adapt_plans_for_legacy_client(definitions: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

Transform the new-shape plan catalog back into the pre-v0.11.324 shape
so older clients (mobile, stable desktop) keep showing the old plan titles
and don't see desktop-only plans.

Hides Operator and Architect (pro) entirely — both are desktop-only.
Drops the legacy suffix + flag from Unlimited so pre-rollout clients
still see it as "Omi Unlimited".

### `legacy_plan_features(plan: PlanType) -> List[str]`

Feature strings matching the pre-v0.11.324 plan catalog.

Mirrors what `get_plan_features` used to return before the Operator /
Architect rename so older clients' UI doesn't change under them.

### `get_plan_type_from_price_id(price_id: str) -> PlanType`

Resolve retained and configured Stripe prices through the catalog.

### `price_ids_match_plan_and_interval(current_price_id: Optional[str], target_price_id: Optional[str], current_interval: Optional[str] = None) -> bool`

### `is_purchasable_price_id(price_id: str) -> bool`

True only if price_id is a currently-purchasable plan price (the active catalog).

Unlike get_plan_type_from_price_id, this deliberately excludes the retained recognition
ledger: retained prices exist for current subscribers' renewals and reconciliation, not as
new checkout or upgrade targets. Use this at the checkout/upgrade request boundary so a
caller cannot select a hidden or deprecated price by posting its ID directly.

### `validate_stripe_price_ids()`

Validate configured Stripe price IDs at startup outside the dev environment.

### `get_plan_display_name(plan: PlanType) -> str`

### `get_chat_quota_snapshot(uid: str, platform: Optional[str] = None, *, firestore_client: Any | None = None, provision: bool = True, required_llm_provider: str | None = None) -> Dict[str, Any]`

Cheap computation of `is_allowed / used / limit / unit / plan` — shared
between the `/v1/users/me/usage-quota` endpoint and the enforcement helper.

Platform is retained for callers; all platforms use the real plan quota.

### `enforce_chat_quota(uid: str, platform: Optional[str] = None, *, firestore_client: Any | None = None, provision: bool = True, required_llm_provider: str | None = None, byok_exempt: bool = True) -> None`

Block or allow a chat request based on the user's plan + usage.

- Flagged ladder/Free shared budgets pause chat at 100%, including BYOK.
- Shared funded-compute admission also pauses legacy/overage tiers at cap.
- Otherwise BYOK users with a validated LLM provider key attached: allowed —
  unless ``byok_exempt`` is False, for surfaces that only ever spend Omi's
  own key regardless of the user's (the realtime hub mints platform tokens).
- Below the funded cap, plans whose catalog exhaustion policy is overage
  are ALLOWED — the call is
  served and the excess accrues a charge. See ``utils.overage``.
- Hard-capped plans: blocked → 402, which the chat endpoint converts into
  a canned AI reply for mobile UX. Plus and Unlimited-v2 are explicitly
  hard-capped by the catalog.

### `enforce_desktop_chat_quota(uid: str, platform: Optional[str] = None, *, byok_exempt: bool = True) -> None`

Quota for the desktop serving plane: production customer data, no Free provision.

Development desktop-backend ADC stays on the compute project for ``agentVm``.
Entitlements read the customer SA (``SERVICE_ACCOUNT_JSON`` or the Auth file).
``byok_exempt=False`` is for surfaces that hand out Omi's own credential no
matter what key the user holds (the realtime hub); a user's Anthropic key
must not buy them a managed OpenAI or Gemini session past the cap.

### `get_basic_plan_limits() -> PlanLimits`

Returns the PlanLimits object for the basic (Free) tier.

### `get_default_basic_subscription() -> Subscription`

Returns a default Subscription object for the basic plan.

### `get_plan_limits(plan: PlanType) -> PlanLimits`

Return typed limits projected from the catalog allocation row.

``None`` means the catalog explicitly declared ``kind=unlimited``. A
finite zero remains zero and is therefore enforced as exhausted.

### `get_plan_features(plan: PlanType, simplified: bool = False) -> List[str]`

Returns the list of feature strings for the given plan.

Args:
    plan: The plan type.
    simplified: If True, returns only plan-differentiating features (for mobile),
                omitting items already shown in the top-level highlights section.
                If False, returns the full feature list (for desktop).

### `find_active_paid_subscription_for_user(uid: str) -> Optional[Subscription]`

Resolve the user's current active *paid* subscription straight from Stripe.

Lists the customer's active subscriptions and returns the first one that
maps to a paid plan (matching this uid's metadata when present). Returns
None if there's no customer, no active paid sub, or Stripe is unreachable.

Used to (a) self-heal a Firestore record stuck on `basic` whose stored
subscription id points at an old/canceled sub, and (b) stop an old
subscription's cancellation webhook from clobbering an active plan when the
user canceled one sub and started another near-simultaneously (possibly on a
different Stripe customer).

### `is_pending_cancellation(subscription: Optional[Subscription], now: Optional[int] = None) -> bool`

### `record_new_buyer_checkout_rejection(target_price_id: Optional[str]) -> None`

Count one checkout rejection under the single-plan rule.

Never raises on the checkout path; the label surfaces are closed by
construction (no ids, no exception text). The reason is a literal at the
call site — the reason-label contract accepts literals only (a variable
needs a reviewed CLOSED_HELPERS helper or debt).

### `new_buyer_single_plan_violation(uid: str, target_price_id: Optional[str]) -> Optional[str]`

`@fresh_reader`

Error text when checkout targets a retired plan, else None.

Omi Pro (`unlimited_v2`) is the only plan sold, on every platform. Call this
AFTER every subscriber escape (same-price reactivation, plan-change
deferrals). Only a current *recurring* personal subscription on the target's
own plan is exempt — a granted plan (`pi_…` PaymentIntent or no
subscription id) is not a personal subscription.

### `can_user_make_payment(uid: str, target_price_id: Optional[str] = None) -> Tuple[bool, str]`

`@fresh_reader`

Checks if a user can make a new payment based on their current subscription status.

Args:
    uid: User ID
    target_price_id: Optional target price ID to check if this is an upgrade/downgrade

Returns:
    tuple: (can_pay: bool, reason: str)

### `get_monthly_usage_for_subscription(uid: str, *, ready_only: Literal[False] = False) -> Dict[str, Any]`

`@overload`

### `get_monthly_usage_for_subscription(uid: str, *, ready_only: Literal[True]) -> Dict[str, Any] | None`

`@overload`

### `get_monthly_usage_for_subscription(uid: str, *, ready_only: bool = False) -> Dict[str, Any] | None`

Gets the current monthly usage for subscription purposes, considering the launch date from env variables.
The launch date format is expected to be YYYY-MM-DD.
Legacy mode treats unset, invalid and future dates as zero usage. Dispatch
enforcement rejects missing/invalid configuration; an explicit future date
is the intentionally unlaunched policy in both modes.

### `transcription_allowance_seconds(plan: PlanType) -> Optional[int]`

The plan's managed transcription allowance, from the catalog alone.

``None`` is unlimited. Deliberately not ``get_plan_limits``: that path lets
the ``BASIC_TIER_MINUTES_LIMIT_PER_MONTH`` / ``PLUS_TIER_MINUTES_LIMIT_PER_MONTH``
environment overlays outrank the catalog, and no plan quota may be read
from the environment (NOW.md item 4). Production's overlay equals the
catalog today (basic 300 min, plus 1,500 min), so this changes no served
number there; only a divergent overlay (dev's) stops applying.

### `resolve_transcription_allowance(uid: str, source: Optional[str] = None, *, subscription: Any = _UNRESOLVED, usage: Any = _UNRESOLVED, byok_active: Any = _UNRESOLVED, omi_funded: bool = False, usage_cache: Any = None, provision_subscription: bool = True, ready_usage_only: bool = False) -> TranscriptionAllowance`

Resolve the managed-transcription allowance for one uid, once. Never raises.

``source`` is the listen-WS ``source`` query param (``desktop``, ``omi``,
``phone_call``, ...) or the HTTP ``X-App-Platform`` header. It is retained
for callers; all sources use the same allowance authority.

``subscription`` / ``usage`` / ``byok_active`` let a caller that has
already read the valid subscription (``None`` when there is none), the
monthly usage and the BYOK enrolment pass them in, so the startup snapshot
and this answer come from the same reads.

Spend admission passes ``provision_subscription=False``: checking an
allowance must not create a subscription or restore an erased user root.

Order: reviewer → BYOK → plan → unlimited → remaining. A
subscription the lookup calls invalid (an inactive basic account) has no
managed minutes; an expired paid subscription is downgraded to a fresh
basic one by that lookup and gets basic's minutes. Any dependency that
cannot be read, and any usage record that cannot be trusted, resolves to
the free local path rather than a billed socket.

### `has_transcription_credits(uid: str, source: Optional[str] = None) -> bool`

Whether the user may open Omi's managed STT right now — a thin wrapper over the one resolver.

``source`` is the listen-WS ``source`` query param (see
:func:`resolve_transcription_allowance`).

### `conversation_processing_past_cap_enabled() -> bool`

### `resolve_conversation_processing_allowance(uid: str, source: Optional[str] = None, *, subscription: Any = _UNRESOLVED, usage: Any = _UNRESOLVED, byok_active: Any = _UNRESOLVED) -> ConversationProcessingAllowance`

Resolve the Omi-paid conversation-processing budget for one uid. Never raises.

Uses the catalog's monthly listening allowance as the processing budget and
meters it from ``speech_seconds`` (not ``transcription_seconds``). Lookup
failures fail open so a Firestore blip cannot strip summaries from fair
paid use (#12663).

### `has_conversation_processing_credits(uid: str, source: Optional[str] = None) -> bool`

Whether Omi may run paid structuring/summary/memory for this user right now.

Custom-STT does not skip this check. See :func:`resolve_conversation_processing_allowance`.

### `should_skip_omi_paid_postprocessing(uid: str, *, uses_custom_stt: bool, source: Optional[str] = None) -> bool`

Skip Omi-paid structuring/summary/memory for an exhausted custom-STT session.

Regular conversations stay bounded by transcription credits at listen
time and are never skipped here. Custom-STT skips those credits, so this
is the remaining cap. Fail-open on errors so a lookup blip cannot strip
summaries (#12663).

### `get_remaining_transcription_seconds(uid: str, source: Optional[str] = None) -> int | None`

Managed transcription seconds left this month — a thin wrapper over the one resolver.

``None`` means unlimited (unlimited plans, BYOK, reviewers); ``0`` means
spent, inactive or unresolvable. Used for the freemium switch to
on-device transcription.

### `reconcile_basic_plan_with_stripe(uid: str, subscription: Subscription | None, *, stripe_snapshot: Optional[Dict[str, Any]] = None) -> Subscription | None`

If Firestore says `basic`, or a paid plan whose period has passed, but Stripe holds an
active paid subscription, fix it once by reconciling with Stripe.
When requested, share the retrieved Stripe snapshot with the caller's recovery check.

### `get_usage_units(uid: str) -> dict`

Storefront display projection; enforcement remains separately flagged.

## Internal functions

### `_configured_plan_price_id(plan: PlanType, interval: str) -> Optional[str]`

### `_platform_hidden_plans(platform: Optional[str]) -> Set[PlanType]`

Plans hidden from the purchase catalog per platform.

Mobile sells Plus + Unlimited; desktop sells Operator + Architect; web sells
all four. Neo is deprecated everywhere and hidden on every platform. A
subscriber on a hidden plan still sees it via `filter_plans_for_user`'s
current-plan escape (Neo) or the mobile manage-only fast path (Operator /
Architect). See .github/agent-docs/plan-catalog.md.

### `_legacy_overlay(env_name: str) -> Tuple[bool, Optional[int]]`

Read a pre-catalog quota overlay, honoring the sentinel it was written under.

These env vars predate the catalog and were authored when ``0`` meant
*unlimited* -- production sets BASIC_TIER_WORDS_TRANSCRIBED_LIMIT_PER_MONTH and
BASIC_TIER_INSIGHTS_GAINED_LIMIT_PER_MONTH to exactly ``0`` on that meaning.
The catalog retires the sentinel, but retiring it must not silently
*reinterpret configuration that is already deployed*: reading those zeros as a
finite zero would hand every Free user a zero words/insights allowance and
advertise "0 words transcribed per month".

So the sentinel is honored where the legacy value is read, and only there. The
catalog's own values use the typed representation and are untouched. D2 deletes
these overlays, and this bridge goes with them.

Returns ``(present, value)``; ``value`` is ``None`` for a legacy unlimited zero.

### `_basic_transcription_overlay() -> Tuple[int, Optional[int]]`

Resolve ``(minutes, seconds)`` for Free transcription.

``seconds`` is ``None`` when the allowance is unlimited. Charts currently set
300, so the legacy-zero branch is latent -- but reading a deployed ``0`` as a
finite zero would make ``has_transcription_credits`` return False for every Free
user, which is the same inversion as words/insights with worse consequences.

### `_catalog_or_legacy_basic_limit(allocation: str) -> Optional[int]`

Return a catalog limit, preserving the temporary Basic env overlays.

D2 removes these per-service plan quota overlays. Until then, the catalog
remains the default and a configured overlay remains effective at runtime.
``None`` is the only unlimited representation; zero is a finite zero.

### `_effective_plan_limit(plan: PlanType, allocation: str) -> Optional[int]`

Resolve a typed allocation from the catalog plus temporary legacy overlays.

### `_legacy_chat_env_name(plan: PlanType, unit: str) -> str`

Return the historical chat overlay name for a catalog plan/unit.

### `_effective_chat_limit(plan: PlanType) -> Optional[int]`

Return the catalog chat limit in its declared unit.

Chat env overlays are retained only as a migration bridge until D2 removes
plan quota values from service configuration. Reporting and admission both
call this helper, so an overlay cannot recreate the old B3 disagreement.

### `_chat_allowance_text(plan: PlanType) -> str`

### `_transcription_allowance_text(plan: PlanType) -> str`

### `_has_active_stripe_subscription(uid: str) -> bool`

Check Stripe directly for active subscriptions owned by this user.

This catches cases where Firestore hasn't been updated yet (e.g. webhook
write hasn't propagated) but Stripe already has an active subscription.

### `_target_price_is_unlimited_v2(target_price_id: Optional[str]) -> bool`

### `_rejected_price_plan_label(target_price_id: Optional[str]) -> str`

### `_zero_initialize_rejection_children() -> None`

Create every reachable label child so each series is born at 0.

A Counter child does not exist until its first ``.inc()``, and then reads
as a flat 1, invisible to rate()/increase() on a rare counter. Reasons are
literals at each call site (see the recorders above).

### `_has_personal_recurring_subscription(subscription: Any) -> bool`

True when this stored entitlement is a personal recurring Stripe subscription.

Organization grants store a one-time PaymentIntent (`pi_…`) in the legacy
`stripe_subscription_id` field (see `_try_reactivate_subscription` and
billing_reconciliation's `manual_payment_entitlement` bucket), and some
grant shapes carry no id at all. A granted plan without a personal
subscription is a new buyer for the single-plan rule: the exemption is
only for a current recurring subscriber.

### `_closed(reason: str, *, limit_seconds: Optional[int] = 0) -> TranscriptionAllowance`

No managed minutes; preserve a known total without reopening enforcement.

A zero total here means unresolved, not unlimited. Snapshot serialization
retains its existing finite plan cap when this result has no known total.

### `_usage_seconds(usage: Any) -> Optional[int]`

Transcription seconds used this month, or ``None`` when the record is not trustworthy.

### `_processing_closed(reason: str) -> ConversationProcessingAllowance`

### `_usage_speech_seconds(usage: Any) -> Optional[int]`

Speech seconds attributed this month, or ``None`` when the record is not trustworthy.

Custom-STT sessions record ``speech_seconds`` without ``transcription_seconds``
so the LLM processing budget can move independently of STT billing.

### `_stored_paid_period_lapsed(subscription: Subscription) -> bool`
