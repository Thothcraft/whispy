# `routers.referrals`

<small>`routers/referrals.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/referrals.py)</small>

## class `ReferralLinkResponse(BaseModel)`

- **`referral_url`** = `str`

## class `ReferralClaimRequest(BaseModel)`

- **`code`** = `str`

## class `ReferralClaimResponse(BaseModel)`

- **`claimed`** = `bool`
- **`trial_days`** = `int`

## class `CampaignSnapshotResponse(BaseModel)`

- **`campaign_id`** = `str`
- **`enabled`** = `bool`
- **`referral_url`** = `str | None`
- **`qualified_purchases`** = `int`
- **`milestone_progress`** = `int | None`
- **`earned_months`** = `int | None`
- **`claimed_months`** = `int`
- **`claimable_months`** = `int`
- **`reward_status`** = `str`
- **`reason`** = `str | None`

## class `CampaignAttributionResponse(BaseModel)`

- **`campaign_id`** = `str`
- **`state`** = `str`
- **`checkout_url`** = `str`
- **`discount_percent`** = `int`

## Functions

### `get_referral_link(uid: str = Depends(auth.get_current_user_uid)) -> ReferralLinkResponse`

`@router.get('/v1/users/me/referral', response_model=ReferralLinkResponse)`

### `capture_referral(code: str) -> RedirectResponse`

`@router.get('/r/{code}', response_class=RedirectResponse)`

### `claim_referral(body: ReferralClaimRequest, uid: str = Depends(auth.get_current_user_uid)) -> ReferralClaimResponse`

`@router.post('/v1/users/me/referral/claim', response_model=ReferralClaimResponse)`

### `get_campaign(request: Request, uid: str = Depends(auth.get_current_user_uid_readonly))`

`@router.get('/v2/users/me/referral/campaign', response_model=CampaignSnapshotResponse)`

### `claim_campaign(request: Request, uid: str = Depends(auth.get_current_user_uid_readonly))`

`@router.post('/v2/users/me/referral/campaign/claim', response_model=CampaignSnapshotResponse)`

### `attribute_campaign(body: ReferralClaimRequest, uid: str = Depends(auth.get_current_user_uid_readonly))`

`@router.post('/v2/users/me/referral/campaign/attribution', response_model=CampaignAttributionResponse)`

### `async campaign_shopify_webhook(request: Request)`

`@router.post('/v2/referrals/shopify/webhook')`

## Internal functions

### `_require_campaign_ready(adapter)`

### `_campaign_error(error)`
