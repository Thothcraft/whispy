# `routers.storefront`

<small>`routers/storefront.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/storefront.py)</small>

Versioned first-party plans sheet. Old payment and user APIs remain unchanged.

## Functions

### `get_storefront(source: Optional[str] = Query(None, description='Paywall Opened source vocabulary (#21337)'), trigger: Optional[Literal['proactive_agent', 'screen_context', 'usage_budget', 'mcp_daily_cap']] = Query(None), locale: Optional[str] = Query(None, description='BCP 47 tag. Unknown locales fall back to en.'), uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid_no_byok_validation, 'storefront:plans')), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'), x_app_version: Optional[str] = Header(None, alias='X-App-Version'))`

`@router.get('/v2/payments/plans', response_model=StorefrontResponse, tags=['payments'])`

## Internal functions

### `_degraded(from_mode: str, to_mode: str) -> None`

### `_retrieve_price(price_id: str) -> dict[str, Any]`

### `_usage(uid: str, subscription: Subscription, locale: str | None = None) -> StorefrontUsage`
