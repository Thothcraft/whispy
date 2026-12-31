# `plan_display_name.dart`

<small>`pages/settings/widgets/plans/plan_display_name.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/plans/plan_display_name.dart)</small>

## Functions

### `planTitleForTier(String tierId, List<SubscriptionPlan> availablePlans)`

Canonical product name for known IDs; backend title for a future tier.

### `planDisplayName(PlanType plan, List<SubscriptionPlan> availablePlans, AppLocalizations l10n)`

Canonical product names for known IDs, even when a cached catalog has an old title.
Future plans may use their server title. Product names are not translated.

### `currentPlanDisplayName(BuildContext context, UserSubscriptionResponse? response)`

[planDisplayName] for the signed-in user's current subscription; "Free Plan" when there is
none yet.
