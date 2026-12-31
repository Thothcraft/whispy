# `server.endpoints.activity_endpoints`

<small>`server/endpoints/activity_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/activity_endpoints.py)</small>

Activity Feed Endpoints.

This module provides endpoints for tracking and retrieving user activity,
including device events, file uploads, and system events.

## Functions

### `async get_recent_activity(limit: int = Query(20, ge=1, le=100, description='Maximum number of activities to return'), hours: int = Query(24, ge=1, le=168, description='Hours to look back'), db: Session = Depends(get_db), current_user = Depends(get_current_user)) -> Dict[str, Any]`

`@router.get('/recent', response_model=Dict[str, Any])`

Get recent activity feed for the current user.

Returns a chronologically sorted list of recent events including:
- Device connections/disconnections
- File uploads
- Model registrations
- AI queries

### `async get_activity_stats(db: Session = Depends(get_db), current_user = Depends(get_current_user)) -> Dict[str, Any]`

`@router.get('/stats', response_model=Dict[str, Any])`

Get activity statistics for dashboard display.

Returns counts and stats for devices, files, and models.
