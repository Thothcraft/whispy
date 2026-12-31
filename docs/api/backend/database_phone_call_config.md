# `database.phone_call_config`

<small>`database/phone_call_config.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/phone_call_config.py)</small>

Catalog-backed defaults with a live Firestore overlay for phone-call policy.

The catalog's ``allocation_profiles.phone_calls`` owns the default monthly
allowance and duration for each phone-call profile. Firestore remains a live
operational override at the catalog-declared ``legacy_runtime_override`` path:
known fields are applied, the effective overlay is returned with catalog
revision/SHA metadata, and shared fallback telemetry records its use.

Stored in Firestore so limits can be tuned without a redeploy:

  Collection: phone_call_config
  Document ID: default
  Fields:
    free_plan: {
      monthly_call_limit: int,        # 0 = feature disabled for free users
      max_duration_seconds: int,      # per-call ceiling (None/0 = no cap)
      allowed_countries: list[str],   # ISO-2 codes; empty/missing = no restriction
    }
    paid_plan: {                      # optional; defaults to unlimited if missing
      monthly_call_limit: int | None,
      max_duration_seconds: int | None,
      allowed_countries: list[str],
    }

Setting `free_plan.monthly_call_limit` to 0 makes the feature behave as
paid-only (same as before this config existed).

**`_CACHE_KEY`** = `'phone_call_config:default'`

**`_CACHE_TTL_SECONDS`** = `60`

**`_LOGGER`** = `logging.getLogger(__name__)`

**`_OVERLAY_TELEMETRY_TTL_SECONDS`** = `_CACHE_TTL_SECONDS`

**`_OVERLAY_TELEMETRY_MAX_ENTRIES`** = `32`

**`_DEFAULT_FREE_PLAN`** = `_profile_default('free')`

**`_DEFAULT_PAID_PLAN`** = `_profile_default('paid')`


## Functions

### `is_paid_phone_call_plan(plan: PlanType | str | None) -> bool`

Return the catalog-declared phone-call membership for ``plan``.

### `get_free_plan_config() -> Dict[str, Any]`

### `get_paid_plan_config() -> Dict[str, Any]`

### `get_config_for_plan(plan: PlanType | str | None) -> Dict[str, Any]`

Resolve config using the catalog's phone-call profile for ``plan``.

## Internal functions

### `_profile_default(name: str) -> Dict[str, Any]`

### `_fetch_config() -> Dict[str, Any]`

### `_get_config() -> Dict[str, Any]`

### `_phone_call_profile_for_plan(plan: PlanType | str | None) -> str`

Resolve phone-call membership from the catalog, with Basic as fallback.

### `_merge_defaults(override: Optional[Dict[str, Any]], defaults: Dict[str, Any]) -> Dict[str, Any]`

Overlay a Firestore override onto the catalog-derived defaults.

An explicit ``None`` in the override is preserved (so ops can set
``max_duration_seconds: null`` in Firestore to clear the default cap).
Only keys known to ``defaults`` are honored. Unknown override keys are
ignored and surfaced in the effective-overlay metadata so a typo in
Firestore cannot silently become policy.

### `_declared_override(override: object, defaults: Dict[str, Any]) -> Dict[str, Any]`

Return only known Firestore fields that are declared for this overlay.

### `_ignored_override_fields(override: object, defaults: Dict[str, Any]) -> tuple[str, ...]`

Return Firestore fields that are present but not declared by the profile.

### `_override_declaration(profile: str) -> tuple[str | None, str | None, str | None]`

Return the catalog-declared path, document, and field for an overlay.

### `_overlay_signature(override: Dict[str, Any]) -> str`

Hash effective override values without putting values in telemetry labels.

### `_record_effective_overlay(profile: str, fields: tuple[str, ...], *, has_undeclared_fields: bool, signature: str) -> None`

Emit shared fallback telemetry for a declared Firestore overlay.

The bounded TTL map prevents a hot call path from emitting one warning per
request, while the value signature ensures a live change to the same field
is visible as a new effective overlay.

### `_effective_config(profile: str, raw_config: Dict[str, Any]) -> Dict[str, Any]`
