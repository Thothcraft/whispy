# `routers.notifications`

<small>`routers/notifications.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/notifications.py)</small>

## Functions

### `save_token(data: SaveFcmTokenRequest, uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'), x_device_id_hash: Optional[str] = Header(None, alias='X-Device-Id-Hash')) -> FcmTokenResponse`

`@router.post('/v1/users/fcm-token', response_model=FcmTokenResponse)`

### `sync_user_time_zone(data: SyncUserTimeZoneRequest, uid: str = Depends(auth.get_current_user_uid)) -> FcmTokenResponse`

`@router.put('/v1/users/time-zone', response_model=FcmTokenResponse)`

Persist the device's IANA timezone without requiring push notification registration.

### `send_notification_to_user(data: Dict[str, Any], secret_key: str = Header(...)) -> Dict[str, str]`

`@router.post('/v1/notification')`

### `send_app_notification_to_user(request: Request, data: Dict[str, Any], authorization: Optional[str] = Header(None)) -> JSONResponse`

`@router.post('/v1/integrations/notification', response_model=IntegrationNotificationResponse)`
