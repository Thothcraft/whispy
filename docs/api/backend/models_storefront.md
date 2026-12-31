# `models.storefront`

<small>`models/storefront.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/storefront.py)</small>

Versioned copy with optional raw-money templates for currency-safe clients.

## class `StorefrontPrice(BaseModel)`

- **`price_id`** = `str | None`
- **`interval`** = `Literal['month', 'year']`
- **`amount_minor`** = `int`
- **`currency`** = `str`
- **`headline`** = `str`
- **`subline`** = `str | None`
- **`renewal_line`** = `str | None`
- **`months_free`** = `int | None`
- **`confirm_lines`** = `list[str] | None`
- **`cta_label`** = `str | None`
- **`cta_label_template`** = `str | None`
- **`saving_minor`** = `int | None`
- **`confirm_line_templates`** = `list[str] | None`

**Internal methods**

### `_omit_empty_optionals(self, handler)`

`@model_serializer(mode='wrap')`

## class `StorefrontTier(BaseModel)`

- **`tier_id`** = `str`
- **`plan_id`** = `str`
- **`name`** = `str`
- **`recommended`** = `bool`
- **`is_current`** = `bool`
- **`hours_line`** = `str`
- **`bullets`** = `list[str]`
- **`action`** = `Literal['checkout', 'current', 'none']`
- **`cta_label`** = `str | None`
- **`blocked_line`** = `str | None`
- **`compact`** = `bool`
- **`prices`** = `list[StorefrontPrice]`

## class `StorefrontCurrent(BaseModel)`

- **`plan_id`** = `str`
- **`name`** = `str`
- **`price_id`** = `str | None`
- **`interval`** = `Literal['month', 'year'] | None`
- **`legacy`** = `bool`
- **`cancel_at_period_end`** = `bool`
- **`line`** = `str`
- **`legacy_note`** = `str | None`
- **`amount_minor`** = `int | None`
- **`currency`** = `str | None`
- **`line_template`** = `str | None`

**Internal methods**

### `_omit_absent_money(self, handler)`

`@model_serializer(mode='wrap')`

## class `StorefrontUsage(BaseModel)`

- **`kind`** = `Literal['usage_budget', 'transcription', 'unavailable']`
- **`percent`** = `int | None`
- **`period_id`** = `str | None`
- **`reset_label`** = `str | None`
- **`meter_line`** = `str | None`
- **`hours_left`** = `int | None`
- **`nudge_line`** = `str | None`
- **`more_label`** = `str | None`
- **`pro_gates`** = `list[str]`
- **`mcp_cap_reached`** = `bool`

**Internal methods**

### `_omit_inactive_cap(self, handler)`

`@model_serializer(mode='wrap')`

## class `StorefrontCapChoice(BaseModel)`

- **`title`** = `str`
- **`body`** = `str`
- **`upgrade_label`** = `str`
- **`on_device_label`** = `str`
- **`dont_ask_again_label`** = `str`
- **`on_device_upgrade_line`** = `str`

## class `ChatAtCap(BaseModel)`

- **`state`** = `Literal['paused']`
- **`title`** = `str`
- **`body`** = `str`
- **`reset_at`** = `int`
- **`reset_line`** = `str`
- **`trigger`** = `Literal['usage_budget']`
- **`upgrade_plan`** = `str | None`
- **`upgrade_label`** = `str | None`

## class `StorefrontResponse(BaseModel)`

- **`schema_version`** = `Literal[2]`
- **`catalog_revision`** = `int`
- **`show_subscription_ui`** = `bool`
- **`header`** = `str | None`
- **`current`** = `StorefrontCurrent | None`
- **`usage`** = `StorefrontUsage`
- **`tiers`** = `list[StorefrontTier]`
- **`yearly_toggle_label`** = `str | None`
- **`at_cap`** = `StorefrontCapChoice | None`
- **`chat_at_cap`** = `ChatAtCap | None`

**Internal methods**

### `_omit_inactive_cap(self, handler)`

`@model_serializer(mode='wrap')`
