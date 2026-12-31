# `utils.referral_campaign`

<small>`utils/referral_campaign.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/referral_campaign.py)</small>

Versioned Pocket-match amounts and explicit Omi implementation policy.

Pocket evidence establishes amounts/milestones only. Omi choices: existing accounts
are eligible, attribution precedes purchase, a refunded order cannot qualify again,
manual claim starts calendar months when commercial paid access is no longer active.
Links and unclaimed rewards have no configured expiry in this policy version.

**`UID_PATTERN`** = `re.compile('^[A-Za-z0-9:_-]{1,128}$')`


## class `CampaignPolicy`

Decorators: `dataclass(frozen=True)`

- **`campaign_id`** = `str`
- **`environment`** = `str`
- **`discount_percent`** = `int`
- **`friend_cap`** = `int`
- **`milestones`** = `tuple[tuple[int, int], ...]`
- **`expires_at`** = `int | None`
- **`choices`** = `str`

### `digest(self) -> str`

`@property`

## Functions

### `current_policy() -> CampaignPolicy`

### `campaign_code(uid: str, *, policy: CampaignPolicy | None = None, secret: bytes | None = None) -> str`

### `decode_campaign_code(code: str, *, policy: CampaignPolicy | None = None, secret: bytes | None = None, now: datetime | None = None) -> str`

### `campaign_link(uid: str, *, policy: CampaignPolicy | None = None) -> str`

### `hardware_landing_url(code: str, policy: CampaignPolicy) -> str`

### `unlocked_months(qualified: int, policy: CampaignPolicy) -> int`

### `milestone_progress(state: Mapping[str, Any]) -> int`

Retain consumed milestone credit without calling refunded orders purchases.

### `add_calendar_months(start: datetime, months: int) -> datetime`

### `commercial_access_active(subscription: Any, now: datetime) -> bool`

### `effective_subscription_payload(subscription: Mapping[str, Any], grant: Mapping[str, Any] | None, *, now: datetime | None = None) -> dict[str, Any]`

Compose access only; commercial subscription metadata stays stored untouched.

### `requeue_grant_for_paid_period(grant: Mapping[str, Any] | None, subscription: Mapping[str, Any], *, now: datetime) -> dict[str, Any] | None`

Account paid coverage as intervals while preserving the promo obligation.

### `campaign_snapshot(state: Mapping[str, Any] | None, *, enabled: bool, referral_url: str | None = None, reason: str | None = None, now: datetime | None = None, policy: CampaignPolicy | None = None) -> dict[str, Any]`

## Internal functions

### `_encode(value: bytes) -> str`

### `_decode(value: str) -> bytes`

### `_secret(secret: bytes | None) -> bytes`
