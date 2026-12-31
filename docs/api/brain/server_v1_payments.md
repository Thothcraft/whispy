# `server.v1.payments`

<small>`server/v1/payments.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/payments.py)</small>

omi-compatible plans, payments and usage routes (D-09).

Shapes follow omi's ``backend/routers/payment.py`` / ``users.py`` so the
forked omi apps' paywall and usage screens work against Brain:

    GET    /v1/payments/available-plans
    POST   /v1/payments/checkout-session        {price_id}
    POST   /v1/payments/billing-portal
    DELETE /v1/payments/subscription            cancel at period end
    POST   /v1/stripe/webhook                   (same handler as /api/stripe/webhook)
    GET    /v1/users/me/subscription
    GET    /v1/users/me/usage
    GET    /v1/entitlements/me                  user or Room1 device token
    POST   /v1/usage/report                     Room1 device token, counters only
    POST   /v1/auth/firebase                    Firebase ID token → Brain session

omi encodes "unlimited" as ``0`` in ``*_limit`` integer fields; the same
sentinel is used here.

## class `CheckoutIn(BaseModel)`

- **`price_id`** = `str`

## class `UsageReportIn(BaseModel)`

- **`period`** = `str`
- **`seq`** = `int`
- **`transcription_seconds`** = `float`
- **`chat_questions`** = `float`
- **`words_transcribed`** = `float`
- **`memories_created`** = `float`

## class `FirebaseIn(BaseModel)`

- **`id_token`** = `str`

## Functions

### `async available_plans(current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.get('/payments/available-plans')`

### `async checkout_session(body: CheckoutIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/payments/checkout-session')`

### `async billing_portal(current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.post('/payments/billing-portal')`

### `async cancel_subscription(current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.delete('/payments/subscription')`

### `async stripe_webhook(request: Request)`

`@router.post('/stripe/webhook')`

### `async my_subscription(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/users/me/subscription')`

### `async my_usage(period: str = 'monthly', current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/users/me/usage')`

### `async my_entitlements(request: Request, db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/entitlements/me')`

### `async usage_report(body: UsageReportIn, request: Request, db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/usage/report')`

### `async firebase_exchange(body: FirebaseIn, db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/auth/firebase')`

## Internal functions

### `_stripe()`

### `_limit(value: Optional[float]) -> int`

### `_period_end(user: User) -> Optional[int]`

### `_caller(request: Request, db: Session)`
