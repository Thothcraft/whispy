# `routers.mobile_feedback`

<small>`routers/mobile_feedback.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/mobile_feedback.py)</small>

Authenticated mobile summary and recording quality feedback.

## Functions

### `submit_mobile_feedback(payload: MobileFeedbackRequest, x_app_platform: str | None = Header(None, alias='X-App-Platform'), x_app_version: str | None = Header(None, alias='X-App-Version'), x_app_build: str | None = Header(None, alias='X-App-Build'), uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'memories:modify'))) -> MobileFeedbackReceipt`

`@router.post('/v1/mobile/feedback', response_model=MobileFeedbackReceipt, status_code=201)`

Persist one explicit mobile feedback action.

Summary targets are authenticated conversation ids. Recording targets are
authenticated recording-session ids whose user-scoped binding is read
before the write. The idempotency key is scoped to the authenticated UID,
so a retry is safe while a reused key with a different payload is rejected.

## Internal functions

### `_provenance_from_conversation(conversation: Optional[dict[str, Any]]) -> dict[str, Any]`

Copy only fields the backend already owns; leave unknowns absent.

### `_header_or_payload(header: str | None, payload: str | None, *, max_length: int) -> str | None`
