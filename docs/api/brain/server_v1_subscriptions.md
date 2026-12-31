# `server.v1.subscriptions`

<small>`server/v1/subscriptions.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/subscriptions.py)</small>

/v1/subscriptions — outbound webhook endpoints for node events.

Each subscription POSTs matching ``node_event`` rows to ``url`` as they
land (via ``event_delivery.enqueue`` on ``_write_event``). Bodies are
signed ``X-Thoth-Signature: sha256=<hmac(secret, body)>`` when a secret
is set; deliveries retry with backoff and are inspectable via
``GET /v1/subscriptions/{id}/deliveries``.

## class `SubscriptionIn(BaseModel)`

- **`url`** = `str`
- **`secret`** = `Optional[str]`
- **`kinds`** = `Optional[List[str]]`
- **`device_id`** = `Optional[str]`
- **`enabled`** = `bool`

## Functions

### `async list_subscriptions(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('')`

### `async create_subscription(body: SubscriptionIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('', status_code=201)`

### `async delete_subscription(sub_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/{sub_id}')`

### `async update_subscription(sub_id: int, body: SubscriptionIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.put('/{sub_id}')`

### `async list_deliveries(sub_id: int, limit: int = Query(50, ge=1, le=500), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{sub_id}/deliveries')`

## Internal functions

### `_owned(sub_id: int, user: User, db: Session) -> EventSubscription`
