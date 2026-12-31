# `server.audit`

<small>`server/audit.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/audit.py)</small>

Audit event recording for security-relevant actions.

## Functions

### `audit(db: Session, action: str, *, user_id: Optional[int] = None, device_id: Optional[int] = None, detail: Optional[Dict[str, Any]] = None, ip_address: Optional[str] = None, commit: bool = True) -> None`

Append an audit event. Never raises into the request path.
