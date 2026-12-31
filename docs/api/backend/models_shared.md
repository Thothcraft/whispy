# `models.shared`

<small>`models/shared.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/shared.py)</small>

## class `EmptyResponse(BaseModel)`

200 response with no body. Use for endpoints that return nothing meaningful.

## class `StatusResponse(BaseModel)`

Canonical ack response for `{'status': str}` endpoints (deletes, mutations, bulk ops).

Prefer this over hand-built `{'status': 'ok'}` dicts. Domain-specific status
responses (e.g. `IntegrationNotificationResponse`) may stay in their domain
module, but generic acks should use this.

- **`status`** = `str`
