# `routers.episodes`

<small>`routers/episodes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/episodes.py)</small>

Episodes API: the live occasion overlay the mobile app lists and opens.

``enabled`` in every read is the server capability. With ``EPISODES_ENABLED``
off it is false and the app keeps today's
per-conversation UI; a server that predates this router answers 404, which
the app treats the same way.

A call is admitted when the request's ``X-Omi-App-Channel`` is in
``EPISODES_CLIENT_CHANNELS`` (default ``beta``). A
store, missing or unknown channel answers ``enabled: false`` (404 for writes),
so that client keeps today's UI. Every admitted call is also the
client-capability signal: it leaves the sticky ``episodes:client_seen:{uid}``
marker (``utils/episodes/client_gate.py``, rewritten at most hourly) that listen
and the finalizer require before spending anything.

## Functions

### `list_episodes(start: datetime = Query(..., alias='from'), end: datetime = Query(..., alias='to'), limit: int = Query(50, ge=1, le=100), cursor: Optional[str] = Query(None, max_length=200, pattern='^[A-Za-z0-9_-]+$'), uid: str = Depends(auth.get_current_user_uid), channel: Optional[str] = Header(None, alias=APP_CHANNEL_HEADER), v3_enabled: bool = Depends(_v3_request_admission))`

`@router.get('/v1/episodes', response_model=EpisodeListResponse)`

### `get_live_episode(uid: str = Depends(auth.get_current_user_uid), channel: Optional[str] = Header(None, alias=APP_CHANNEL_HEADER), v3_enabled: bool = Depends(_v3_request_admission))`

`@router.get('/v1/episodes/live', response_model=EpisodeLiveResponse, response_model_exclude_unset=True)`

### `get_episode_for_conversation(conversation_id: str, uid: str = Depends(auth.get_current_user_uid), channel: Optional[str] = Header(None, alias=APP_CHANNEL_HEADER), v3_enabled: bool = Depends(_v3_request_admission))`

`@router.get('/v1/episodes/by-conversation/{conversation_id}', response_model=EpisodeLookupResponse)`

### `get_episode(episode_id: str, uid: str = Depends(auth.get_current_user_uid), channel: Optional[str] = Header(None, alias=APP_CHANNEL_HEADER), v3_enabled: bool = Depends(_v3_request_admission))`

`@router.get('/v1/episodes/{episode_id}', response_model=Episode)`

### `wrap_up_episode(episode_id: str, body: Optional[EpisodeWrapUpRequest] = None, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'episodes:write')), channel: Optional[str] = Header(None, alias=APP_CHANNEL_HEADER), v3_enabled: bool = Depends(_v3_request_admission))`

`@router.post('/v1/episodes/{episode_id}/wrap-up', response_model=Episode)`

### `dismiss_episode_item(episode_id: str, item_id: str, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'episodes:write')), channel: Optional[str] = Header(None, alias=APP_CHANNEL_HEADER), v3_enabled: bool = Depends(_v3_request_admission))`

`@router.post('/v1/episodes/{episode_id}/items/{item_id}/dismiss', response_model=Episode)`

### `assign_episode_speaker(episode_id: str, body: RecordingSpeakerRequest, background_tasks: BackgroundTasks, uid: str = Depends(auth.get_current_user_uid), channel: Optional[str] = Header(None, alias=APP_CHANNEL_HEADER), v3_enabled: bool = Depends(_v3_request_admission))`

`@router.patch('/v1/episodes/{episode_id}/assign-speaker', response_model=RecordingSpeakerResponse, responses={409: {'model': RecordingSpeakerConflict, 'description': 'Recording rename disabled or speaker selection stale'}, 413: {'model': RecordingSpeakerLimit, 'description': 'Recording exceeds the member or segment limit'}})`

### `get_home_feed(limit: int = Query(50, ge=1, le=100), cursor: Optional[str] = Query(None, max_length=4096), uid: str = Depends(auth.get_current_user_uid), channel: Optional[str] = Header(None, alias=APP_CHANNEL_HEADER), v3_enabled: bool = Depends(_v3_request_admission))`

`@router.get('/v1/home/feed', response_model=HomeFeedResponse, tags=['home'])`

### `prepare_home_feed(uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'home:prepare')))`

`@router.post('/v1/home/feed/prepare', response_model=HomeFeedPreparationResponse, tags=['home'])`

## Internal functions

### `_v3_request_admission(uid: str = Depends(auth.get_current_user_uid), channel: Optional[str] = Header(None, alias=APP_CHANNEL_HEADER)) -> bool`

### `_record_episode_request(request: Request, uid: str = Depends(auth.get_current_user_uid), channel: Optional[str] = Header(None, alias=APP_CHANNEL_HEADER), v3_enabled: bool = Depends(_v3_request_admission))`

### `_admitted(uid: str, channel: Optional[str], *, v3_enabled = None) -> bool`

Cohort and client channel, then the capability marker (sync routes run off the loop).

### `_require(uid: str, channel: Optional[str], *, v3_enabled = None) -> None`
