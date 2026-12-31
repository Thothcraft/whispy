# `utils.referrals`

<small>`utils/referrals.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/referrals.py)</small>

**`REFERRAL_COOKIE_NAME`** = `'omi_desktop_referral'`

**`REFERRAL_COOKIE_MAX_AGE_SECONDS`** = `30 * 24 * 60 * 60`

**`REFERRAL_TRIAL_DAYS`** = `30`

**`REFERRAL_SIGNUP_URL`** = `'https://app.omi.me/login'`

**`REFERRAL_NEW_USER_WINDOW_SECONDS`** = `15 * 60`

**`REFERRAL_PROGRAM`** = `'omi_pro_month_v1'`

**`_CODE_PREFIX`** = `'ref1'`

**`_UID_PATTERN`** = `re.compile('^[A-Za-z0-9:_-]{1,128}$')`

**`_PAID_PLAN_VALUES`** = `{PlanType.unlimited.value, PlanType.architect.value, PlanType.operator.value, PlanType.plus.value, PlanType.unlimited_v2`


## class `ReferralCodeError(ValueError)`

## Functions

### `create_referral_code(uid: str, *, secret: Optional[bytes] = None) -> str`

### `referrer_uid_from_code(code: str, *, secret: Optional[bytes] = None) -> str`

### `referral_link(uid: str, *, secret: Optional[bytes] = None, public_base_url: Optional[str] = None) -> str`

### `referral_environment(public_base_url: Optional[str] = None) -> str`

### `referral_signup_url(code: str, *, public_base_url: Optional[str] = None) -> str`

### `is_new_referral_account(creation_timestamp_ms: Optional[int], *, now: Optional[datetime] = None) -> bool`

### `referral_claim_patch(*, referred_uid: str, referrer_uid: str, is_new_user: bool, user_data: Optional[dict[str, Any]], now: Optional[datetime] = None) -> tuple[Optional[dict[str, Any]], str]`

Return the referral entitlement patch and its privacy-safe outcome reason.

## Internal functions

### `_secret(secret: Optional[bytes] = None) -> bytes`

### `_encode(value: bytes) -> str`

### `_decode(value: str) -> bytes`
