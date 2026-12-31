# `routers.calendar_onboarding`

<small>`routers/calendar_onboarding.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/calendar_onboarding.py)</small>

Calendar onboarding router.

Guides new users through Google Calendar connection during onboarding.

## class `CalendarOnboardingStatusResponse(BaseModel)`

- **`connected`** = `bool`
- **`onboarding_completed`** = `bool`
- **`needs_reconnect`** = `bool`
- **`reauth_reason`** = `Optional[str]`
- **`state`** = `str`

## class `CalendarOnboardingSkipResponse(BaseModel)`

- **`skipped`** = `bool`

## class `CalendarOnboardingResetResponse(BaseModel)`

- **`reset`** = `bool`

## Functions

### `get_calendar_onboarding_status(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/calendar/onboarding/status', tags=['calendar_onboarding'], response_model=CalendarOnboardingStatusResponse)`

Return the calendar onboarding state, including whether a previously-connected calendar now
needs reconnecting (its OAuth token expired).

### `skip_calendar_onboarding(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/calendar/onboarding/skip', tags=['calendar_onboarding'], response_model=CalendarOnboardingSkipResponse)`

Mark calendar onboarding as skipped so the prompt is not shown again.

### `reset_calendar_onboarding(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/calendar/onboarding/reset', response_model=CalendarOnboardingResetResponse, tags=['calendar_onboarding'])`

Clear the skipped / reauth flags so the connect-calendar prompt is shown again.

## Internal functions

### `_calendar_onboarding_state(integration: Optional[dict]) -> dict`

Derive the calendar onboarding / reconnect state from the google_calendar integration.

Adds needs_reconnect + reauth_reason so the app can distinguish a never-connected user (show
"Connect calendar") from one whose OAuth token died (show "Reconnect calendar"). The backend
already writes reauth_required/reauth_reason and deletes access_token when a token refresh fails,
but no endpoint surfaced it. The existing connected / onboarding_completed semantics are unchanged.
