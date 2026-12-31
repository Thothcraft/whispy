# `SettingsContentView+BillingHelpers.swift`

<small>`MainWindow/Pages/Settings/Components/SettingsContentView+BillingHelpers.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/Components/SettingsContentView+BillingHelpers.swift)</small>

## enum `SubscriptionPlanPresentation`

## enum `Purchase`

## struct `CurrentPlanCardActions : View`

Trailing actions on the current-plan card. The catalog hides the plan the
reader is already on, so Resubscribe has to live here while a cancellation
is pending. Manage stays available either way.

## enum `TranscriptionAllowancePresentation`

Copy comes from the server's allowance decision, not the synthetic BYOK
subscription flag: an enrolled LLM key alone does not pay for transcription.

## extension `SettingsContentView`

### `isCurrentSubscriptionOperator()`

Returns true when the user's current Stripe price maps to a plan the
backend is calling "Operator". Protects against the wire-level
Operator→Unlimited remapping in `/v1/users/me/subscription`.

### `mediumPeriodDate(_ periodEnd: Int)`

### `planAccentColor(for planId: String)`

### `planSummaryText(for plan: SubscriptionPlanOption)`

### `planSelectionLabel(for plan: SubscriptionPlanOption)`

### `preferredStartingPrice(for plan: SubscriptionPlanOption)`

### `sortedPrices(for plan: SubscriptionPlanOption)`

### `isCurrentSubscriptionPlan(_ plan: SubscriptionPlanOption)`

### `normalizedPlanId(from title: String)`

### `planCatalog(from prices: [AvailablePlanPriceOption])`

### `subscriptionPlanCard(_ plan: SubscriptionPlanOption)`

### `languageName(for code: String)`

Get display name for a language code

### `toggleMonitoring(enabled: Bool)`

### `startGlowPreview()`

### `showAIProfile(_ profile: AIUserProfile?)`

### `deleteCurrentAIProfile()`

### `saveAIProfileEdit()`

### `regenerateAIProfile()`

### `formatMinutes(_ minutes: Int)`

### `formatAnalysisDelay(_ seconds: Int)`

### `formatExtractionInterval(_ seconds: Double)`

### `formatHour(_ hour: Int)`

### `loadBackendSettings()`

### `loadSubscriptionInfo()`

### `refreshPlanUsageDetails()`

### `fetchOverageInfoForPlanUsage()`

### `applySuccessfulSubscriptionRefresh(_ subscription: UserSubscriptionResponse)`

### `checkoutSelection(for priceId: String) -> (plan: String, interval: String)`

### `startCheckout(for priceId: String, selection known: (plan: String, interval: String)? = nil)`

`selection` names the plan and interval when the caller already knows them (the
storefront payload); otherwise they are looked up in the local catalog.

### `openCustomerPortal()`

### `handleBillingFlowCompletion(_ outcome: BillingWebFlowOutcome)`

### `pollForUpdatedSubscription()`

### `completeLocalTestSubscriptionIfNeeded()`

### `isLocalURL(_ url: String)`
