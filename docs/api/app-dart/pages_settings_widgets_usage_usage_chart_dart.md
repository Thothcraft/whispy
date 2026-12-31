# `usage_chart.dart`

<small>`pages/settings/widgets/usage/usage_chart.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/usage/usage_chart.dart)</small>

## enum `UsageMetric`

One unit per chart. The history endpoint supplies UTC hours for Today and
local calendar dates for Month and Year.

### `decode(UsageHistoryPoint point)`

### `index(DateTime date) => switch (period)`

## extension `UsageMetricValue on UsageMetric`

### `value(UsageHistoryPoint point) => switch (this)`

## class `UsageBuckets`

### `peakIndex(UsageMetric metric)`

## class `UsageChart extends StatelessWidget`

### `build(BuildContext context)`

### `dateLabel(int i) => switch (period)`

## Functions

### `formatUsageDuration(int seconds)`
