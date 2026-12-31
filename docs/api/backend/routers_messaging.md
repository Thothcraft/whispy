# `routers.messaging`

<small>`routers/messaging.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/messaging.py)</small>

Authenticated app-side linking; provider webhooks are supplied by adapters.

## Functions

### `mint_link_proof(body: ChannelLinkRequest, uid: str = Depends(with_rate_limit(get_current_user_uid, 'chat:send_message')))`

`@router.post('/v1/messaging/link-proofs', response_model=ChannelLinkProof, tags=['messaging'])`

### `list_links(uid: str = Depends(get_current_user_uid))`

`@router.get('/v1/messaging/links', response_model=ChannelLinksResponse, tags=['messaging'])`

### `unlink(link_id: str, uid: str = Depends(get_current_user_uid))`

`@router.delete('/v1/messaging/links/{link_id}', response_model=ChannelLinkReceipt, tags=['messaging'])`

### `set_visibility(link_id: str, body: ChannelVisibilityRequest, uid: str = Depends(get_current_user_uid))`

`@router.patch('/v1/messaging/links/{link_id}', response_model=ChannelLinkReceipt, tags=['messaging'])`

### `register_adapter(adapter_id, adapter, *, wake = None)`

### `async receive_webhook(adapter_id: str, request: Request)`

`@router.post('/v1/messaging/webhooks/{adapter_id}', status_code=202, tags=['messaging'])`

## Internal functions

### `_admit(uid, channel)`

### `_availability(store, uid)`
