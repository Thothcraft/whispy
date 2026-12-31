# `omi_date_format.dart`

<small>`ui/format/omi_date_format.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/format/omi_date_format.dart)</small>

## class `OmiDateFormat`

The one way to put a date or time on screen (docs/ux-contract.md §8).

Every style follows the app's locale (month names, order, separators) and the device's 24-hour
setting. Never format with a pattern string such as `DateFormat('h:mm a')`: it forces English
order and a 12-hour clock on everyone.

| Style        | en_US example                          | Use                                   |
|--------------|----------------------------------------|---------------------------------------|
| [time]       | 10:43 AM                               | a row inside a day group              |
| [dayHeader]  | Today · Yesterday · Wed, Sep 23 · Wed, Sep 23, 2025 | a group header           |
| [date]       | Sep 23, 2026                           | a date standing alone                 |
| [dateTime]   | Sep 23, 2026 10:43 AM                  | an absolute moment (details, exports) |
| [timestamp]  | 10:43 AM · Yesterday at 10:43 AM · Sep 21 10:43 AM | a moment in a feed        |
| [timeRange]  | 10:17 – 11:19 AM                       | a span (cross-day spans show dates)   |

```dart
final dates = OmiDateFormat.of(context);
Text(dates.time(conversation.startedAt));
```

### `dayHeader(DateTime value)`

Group header: "Today", "Yesterday", a weekday with month and day, and the year when it is not
the current one.

### `dateTime(DateTime value)`

An absolute moment: "Sep 23, 2026 10:43 AM" (locale order and separators).

### `timestamp(DateTime value)`

A moment in a feed: the time today, "Yesterday at 10:43 AM", then month and day (plus the
year when not the current one) with the time.

### `timeRange(DateTime start, DateTime end)`

A span. Same day: "10:17 – 11:19 AM" (the period written once when both ends share it),
"10:17 – 11:19" on a 24-hour clock. Across days: both ends in full.

### `_sharesTrailingPeriod(DateTime start, DateTime end)`

### `_timeWithoutPeriod(DateTime value)`

### `resolveIntlLocale(Locale locale)`

The intl locale name for [locale], degrading to its language and then to `en` when intl has
no date symbols for it (so formatting never throws).
