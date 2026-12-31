# `server.endpoints.admin_endpoints`

<small>`server/endpoints/admin_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/admin_endpoints.py)</small>

Admin endpoints — role=1 required for all routes.

## class `UpdateUserRequest(BaseModel)`

- **`role`** = `Optional[int]`
- **`plan`** = `Optional[str]`
- **`org_name`** = `Optional[str]`
- **`stripe_customer_id`** = `Optional[str]`
- **`stripe_subscription_id`** = `Optional[str]`
- **`plan_expires_at`** = `Optional[str]`

## class `CreatePaymentRequest(BaseModel)`

- **`user_id`** = `int`
- **`amount`** = `int`
- **`currency`** = `str`
- **`plan`** = `str`
- **`status`** = `str`
- **`stripe_payment_intent`** = `Optional[str]`
- **`stripe_invoice_id`** = `Optional[str]`

## class `CreateLabRequest(BaseModel)`

- **`title`** = `str`
- **`description`** = `Optional[str]`
- **`sensor_type`** = `str`
- **`difficulty`** = `str`
- **`questions`** = `List[Dict[str, Any]]`
- **`max_score`** = `int`
- **`is_published`** = `bool`

## Functions

### `require_admin(current_user: User = Depends(get_current_user)) -> User`

### `async admin_stats(admin: User = Depends(require_admin), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/stats')`

Overall platform statistics for the admin dashboard.

### `async list_users(admin: User = Depends(require_admin), db: Session = Depends(get_db), search: Optional[str] = Query(None), role: Optional[int] = Query(None), plan: Optional[str] = Query(None), limit: int = Query(50, le=200), offset: int = Query(0, ge=0)) -> Dict[str, Any]`

`@router.get('/users')`

### `async get_user(user_id: int, admin: User = Depends(require_admin), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/users/{user_id}')`

### `async update_user(user_id: int, data: UpdateUserRequest, admin: User = Depends(require_admin), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.patch('/users/{user_id}')`

### `async delete_user(user_id: int, admin: User = Depends(require_admin), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/users/{user_id}')`

### `async list_payments(admin: User = Depends(require_admin), db: Session = Depends(get_db), limit: int = Query(50, le=200), offset: int = Query(0, ge=0)) -> Dict[str, Any]`

`@router.get('/payments')`

### `async create_payment(data: CreatePaymentRequest, admin: User = Depends(require_admin), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/payments')`

### `async admin_list_labs(admin: User = Depends(require_admin), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/labs')`

### `async create_lab(data: CreateLabRequest, admin: User = Depends(require_admin), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/labs')`

### `async update_lab(lab_id: int, data: CreateLabRequest, admin: User = Depends(require_admin), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.put('/labs/{lab_id}')`

### `async delete_lab(lab_id: int, admin: User = Depends(require_admin), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/labs/{lab_id}')`

## Internal functions

### `_user_dict(u: User) -> Dict[str, Any]`
