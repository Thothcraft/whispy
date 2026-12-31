# `usage_provider.dart`

<small>`providers/usage_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/usage_provider.dart)</small>

## enum `RestoreOutcome`

What Restore Purchases found: a paid plan, the free plan, or no answer.

## class `UsageProvider with ChangeNotifier`

### `_scheduleBacklogRefresh()`

### `dispose()`

### `cancelBacklogDecision()`

A cancelled choice ends its retry identity. An in-flight request owns its
identity until it answers, even if another surface is postponed.

### `processBacklog()`

Called only after confirmation. Keep one UUID through transport errors,
lost replies and ordinary subscription refreshes, across A/B/C surfaces.

### `_prepareOnDeviceNearCap(TranscriptionAllowanceSnapshot? allowance)`

Gets the on-device speech model ready before the cloud minutes run out (S17 flag on only),
and finishes an Android "On Wi-Fi later" choice once its model lands.

### `_finishPhoneOnWifi(SharedPreferencesUtil prefs)`

Android "On Wi-Fi later": downloads the model on Wi-Fi, then persists the phone choice. It
never overrides a source chosen since, and decides pinning by the plan when it finishes.

### `_retryOnWifi()`

The preparer only checks Wi-Fi once; a pending choice listens for the next Wi-Fi itself.

### `debugSetSubscription(UserSubscriptionResponse? value)`

### `debugSetAvailablePlans(Map<String, dynamic>? value)`

### `debugSetUsage(String period, UsageStats stats, List<UsageHistoryPoint> history)`

### `clearUserData()`

Wipes user-scoped state on logout so the next account doesn't inherit
the previous account's subscription/usage (e.g. a stale Pro badge).

### `markAsOutOfCreditsAndRefresh()`

### `fetchSubscription()`

Fetches the subscription; concurrent callers share the request in flight instead of
returning before it lands (the after-sign-up paywall gate awaits this right after sign-in,
while AppShell's own fetch is usually still running).

### `_fetchSubscription().whenComplete(()`

### `restorePurchases()`

Restore Purchases: read the plan again. A read that failed is [RestoreOutcome.failed], never
"Free plan" (ux-contract §17.2): a paying reader must not be told they are free.

### `_releasePaywallOnDevicePin()`

The free plan's phone choice ([PhoneTranscriptionChoice]: the cap switch, the at-cap sheet,
Settings, or the paywall's "switch to free") is permanent: the monthly reset keeps it, and the
reader switches back in Settings. Only a paid plan releases it, so capture returns to Omi (and
audio reaches Omi again, e.g. for audio-bytes webhooks) without the reader asking.

### `_periodKey(String period)`

### `_expireCalendarCaches()`

### `refreshUsageTimeZone()`

Drop local-calendar periods when the device zone or calendar period changes.
All-time usage has no local period boundary and remains reusable.

### `_refreshUsageTimeZone()`

### `_fetchUsageStats(String period)`

### `redeemUserSubscriptionCode(String code)`

### `loadAvailablePlans()`

### `openCustomerPortal()`
