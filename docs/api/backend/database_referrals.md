# `database.referrals`

<small>`database/referrals.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/referrals.py)</small>

## Functions

### `claim_referral_trial(referred_uid: str, referrer_uid: str, *, is_new_user: bool, firestore_client: Any | None = None) -> tuple[bool, str]`

Atomically grant the referred account its one-time 30-day Omi Pro entitlement.
