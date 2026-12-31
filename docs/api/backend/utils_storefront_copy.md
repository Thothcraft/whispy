# `utils.storefront_copy`

<small>`utils/storefront_copy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/storefront_copy.py)</small>

Plans-sheet copy and the recording-hours formula. Clients do not hardcode either.

**`_MONTHS`** = `('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')`

**`_ZERO_DECIMAL_CURRENCIES`** = `frozenset({'bif', 'clp', 'djf', 'gnf', 'jpy', 'kmf', 'krw', 'mga', 'pyg', 'rwf', 'vnd', 'vuv', 'xaf', 'xof', 'xpf'})`

**`_THREE_DECIMAL_CURRENCIES`** = `frozenset({'bhd', 'jod', 'kwd', 'omr', 'tnd'})`

**`_LANGUAGE_ALIASES`** = `{'nb': 'no', 'nn': 'no'}`

**`_BABEL_TAGS`** = `{'no': 'nb', 'zh': 'zh_Hans', 'sr': 'sr_Cyrl'}`


## Functions

### `load_copy() -> dict[str, Any]`

`@lru_cache(maxsize=1)`

### `copy_for(locale: str | None) -> dict[str, Any]`

### `budget_units_for(plan_id: str) -> int | None`

Plan-catalog usage budget when declared, otherwise the presentation rate card.

### `floor_to_nice(value: Decimal) -> int`

<30 → nearest 5; <300 → nearest 10 down; else nearest 100 down.

### `recording_hours(plan_id: str) -> int`

floor_to_nice(budget_units × recording_share / units_per_recorded_hour). Free is fixed.

### `per_day_count(monthly_hours: int) -> int`

### `per_day_phrase(monthly_hours: int, locale: str | None = None) -> str`

monthly ÷ 30. <6 → about N hour(s) a day; 6–16 → all day; >16 → more than one device.

Shipped cards use the per-tier hours_line templates, not this phrase.

### `hours_line(plan_id: str, locale: str | None = None) -> str`

### `recording_hours_left(plan_id: str, percent: float) -> int`

Remaining wall-clock hours, never below zero.

Paid plans reuse the recording-hours definition on the unused units
(remaining × recording_share / units_per_recorded_hour, then floor_to_nice).
Free has no unit budget; scale its fixed hours by the unused share.
A budget percent at or above 100 clamps to 0.

### `bullets(plan_id: str, trigger: str | None, locale: str | None = None) -> list[str]`

### `header(*, legacy: bool, trigger: str | None, percent: float | None, mcp_daily_cap: int | None, locale: str | None = None, cancel_scheduled: bool = False, plan_name_text: str | None = None, period_end: int | None = None) -> str`

### `format_date(timestamp: int, locale: str | None = None) -> str`

Locale month-and-day. English stays `Nov 1` (Babel skeleton MMMd).

### `reset_parts(reset_at: int, locale: str | None = None) -> tuple[str, str]`

### `money(amount_minor: int) -> str`

### `format_money(amount_minor: int, currency: str) -> str`

Format a minor-unit amount in its price currency.

USD uses an unambiguous US$ prefix. Other currencies keep a trailing ISO code.
Thousands separators always apply. A whole major unit drops a trailing
``.00`` (or ``.000``); a non-zero fraction keeps the currency's decimals
(``$499.90``). Zero-decimal currencies such as JPY are not divided by 100.

### `months_free_phrase(count: int, locale: str | None = None) -> str`

### `months_free(monthly_minor: int, annual_minor: int) -> int | None`

12 − annual/monthly, only when the live prices give at least one month.

### `plan_name(plan_id: str, ladder: dict[str, Any]) -> str`

### `current_line(*, plan_id: str, plan_name_text: str, amount_minor: int | None, interval: str | None, period_end: int | None, cancel: bool, legacy: bool, locale: str | None = None, currency: str = 'usd', price_label: str | None = None) -> tuple[str, str | None]`

### `cta_label(*, action: str, tier_plan: str, current_plan: str, locale: str | None = None) -> str | None`

### `monthly_headline(amount_minor: int, locale: str | None = None, currency: str = 'usd') -> str`

Monthly price line. Free is "$0"; a paid month is "{amount}/month".

### `render_price(*, price_id: str | None, interval: str, amount_minor: int, currency: str, monthly_minor: int | None, locale: str | None = None) -> dict[str, Any]`

### `yearly_toggle_label(months: int | None, locale: str | None = None) -> str | None`

### `blocked_line(locale: str | None = None) -> str`

### `yearly_switch_label(*, monthly_minor: int, annual_minor: int, currency: str, locale: str | None = None) -> str | None`

12× monthly − annual, in the price currency. Absent when the yearly price does not save.

### `present_usage(*, plan_id: str, kind: str, percent: float | None, reset_at: int | None, locale: str | None = None) -> dict[str, Any]`

### `chat_at_cap(plan_id: str, reset_at: int, locale: str | None = None) -> dict[str, Any]`

One backend-owned pause state shared by admission, quota and storefront.

## Internal functions

### `_deep_merge(base: Any, overlay: Any) -> Any`

Overlay wins. A missing nested key keeps the base value, so a partial locale cannot drop a section.

### `_locale_key(locale: str | None, locales: dict[str, Any], default: str) -> str`

### `_babel_tag(locale: str | None) -> str`

### `_plural_category(count: int, locale: str | None) -> str`

### `_count_template(group: dict[str, Any], count: int, locale: str | None, *, plural_key: str, one_key: str, many_key: str) -> str`

CLDR category when the catalog has one, otherwise the one/many pair.

### `_recording() -> dict[str, Any]`

### `_share() -> Decimal`

### `_units_per_hour() -> Decimal`

### `_capacity_hours(plan_id: str, raw: Decimal) -> int`

### `_minor_exponent(currency: str) -> int`

### `_period_word(interval: str, locale: str | None) -> str`

### `_wire_percent(percent: float) -> int`

### `_meter_hours_line(text: dict[str, Any], *, shown: int, left: int, reset: str, locale: str | None) -> str`
