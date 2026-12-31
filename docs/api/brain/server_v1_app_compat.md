# `server.v1.app_compat`

<small>`server/v1/app_compat.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/app_compat.py)</small>

Mobile/desktop app surface — the endpoints the Thothcraft app's home
tabs load on start (conversations, memories, action items, folders,
people). Without them the app shows "something went wrong".

Documents are stored per user as JSON in ``app_doc`` (kind, doc_id) so
conversations created by any device — phone, desktop, Room1 — appear in
one history. Shapes match the app's decoders: conversation/memory/folder
lists are bare JSON arrays; action items use ``{"action_items", "has_more"}``.

**`_KINDS`** = `{'conversation', 'memory', 'action_item', 'folder', 'person', 'activity'}`

**`_BROWSER_JOB_STALE_S`** = `120`

**`_SYNC_JOBS_LOCK`** = `threading.Lock()`

**`_MAX_SYNC_FRAME_BYTES`** = `4 * 1024 * 1024`

**`_SYNC_TMP`** = `Path(tempfile.gettempdir()) / 'thoth_sync'`

**`_OPUS_RATE`** = `16000`


## class `BrowserJobRequest(BaseModel)`

- **`url`** = `str`
- **`ops`** = `list[dict]`

## Functions

### `async list_conversations(limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/conversations')`

### `async create_conversation(payload: Dict[str, Any] = Body(...), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/conversations')`

### `async get_conversation(conversation_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/conversations/{conversation_id}')`

### `async delete_conversation(conversation_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.delete('/conversations/{conversation_id}')`

### `async list_action_items(limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/action-items')`

### `async create_action_item(payload: Dict[str, Any] = Body(...), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/action-items')`

### `async action_item_ids(completed: bool = Query(False), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/action-items/ids')`

### `async get_action_item(item_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/action-items/{item_id}')`

### `async patch_action_item(item_id: str, payload: Dict[str, Any] = Body(...), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.patch('/action-items/{item_id}')`

### `async delete_action_item(item_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.delete('/action-items/{item_id}')`

### `async list_folders(user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/folders')`

### `async list_people(user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/users/people')`

### `async post_activity(payload: Dict[str, Any] = Body(...), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/activity')`

### `async get_activity(limit: int = Query(200, ge=1, le=1000), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/activity')`

### `async run_local_task(task: LocalTaskRequest, user: User = Depends(get_current_user))`

`@router.post('/local-tasks/run')`

### `async local_task_list(user: User = Depends(get_current_user))`

`@router.get('/local-tasks')`

Task cards for every client (desktop/macOS/phone): enumerate the
on-host task dirs, newest first.

### `async local_task_file(task_id: str, path: str, user: User = Depends(get_current_user))`

`@router.get('/local-tasks/{task_id}/file')`

Stream one artifact from a task dir (result.md, PNGs, scripts).

### `async local_task_status(task_id: str, user: User = Depends(get_current_user))`

`@router.get('/local-tasks/{task_id}/status')`

Task progress for ChatGPT-style indicators: codex /status activity
+ the task dir's current artifacts.

### `async create_browser_job(job: BrowserJobRequest, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/browser-jobs')`

### `async next_browser_job(wait: int = Query(25, ge=0, le=60), device: str = Query('chrome'), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/browser-jobs/next')`

Claim the oldest pending job for this account. Long-polls up to
``wait`` seconds; ``{"job": null}`` means nothing queued.

### `async finish_browser_job(job_id: str, result: dict = Body(...), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/browser-jobs/{job_id}/result')`

### `async get_browser_job(job_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/browser-jobs/{job_id}')`

### `async list_memories(limit: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@root_router.get('/v3/memories')`

### `async create_memory(payload: Dict[str, Any] = Body(...), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@root_router.post('/v3/memories')`

### `async delete_memory(memory_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@root_router.delete('/v3/memories/{memory_id}')`

### `async sync_local_files(background_tasks: BackgroundTasks, files: List[UploadFile] = File(...), user: User = Depends(get_current_user), audio_start_seconds: Optional[float] = Query(None), audio_end_seconds: Optional[float] = Query(None), x_omi_conversation_geolocation: Optional[str] = Header(None))`

`@root_router.post('/v2/sync-local-files')`

### `async sync_job_status(job_id: str, user: User = Depends(get_current_user))`

`@root_router.get('/v2/sync-local-files/{job_id}')`

### `async list_chat_messages(chat_session_id: Optional[str] = None, limit: int = Query(100, ge=1, le=500), offset: int = Query(0, ge=0), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@root_router.get('/v2/messages')`

### `async clear_chat_messages(chat_session_id: Optional[str] = None, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@root_router.delete('/v2/messages')`

### `async upload_local_chat_files(files: list[UploadFile] = File(...), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@root_router.post('/v2/files')`

### `async post_chat_message(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@root_router.post('/v2/messages')`

### `async initial_message(user: User = Depends(get_current_user))`

`@root_router.post('/v2/initial-message')`

### `async review_items(user: User = Depends(get_current_user))`

`@root_router.get('/v2/review/items')`

### `async review_item_answer(item_id: str, payload: Dict[str, Any] = Body(default={}), user: User = Depends(get_current_user))`

`@root_router.post('/v2/review/items/{item_id}/answer')`

### `async review_changes(user: User = Depends(get_current_user))`

`@router.get('/review/changes')`

### `async review_change_undone(change_id: str, user: User = Depends(get_current_user))`

`@router.post('/review/changes/{change_id}/undo')` `@router.post('/review/changes/{change_id}/redo')`

### `async user_profile(user: User = Depends(get_current_user))`

`@router.get('/users/profile')`

### `async list_integrations(user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/integrations')`

### `async integration_state(app_key: str, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/integrations/{app_key}')`

### `async save_integration(app_key: str, payload: Dict[str, Any] = Body(default={}), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.put('/integrations/{app_key}')`

### `async delete_integration(app_key: str, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.delete('/integrations/{app_key}')`

### `async task_integrations(user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/task-integrations')`

### `async list_file_endpoints(user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@root_router.get('/v2/files/endpoints')`

### `async put_file_endpoint(payload: Dict[str, Any] = Body(default={}), user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@root_router.put('/v2/files/endpoints')`

### `async delete_file_endpoint(name: str, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@root_router.delete('/v2/files/endpoints/{name}')`

### `async proxy_file_endpoint(name: str, op: str, request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@root_router.api_route('/v2/files/proxy/{name}/{op:path}', methods=['GET', 'PUT', 'POST', 'DELETE'])`

## Internal functions

### `_normalize(kind: str, doc: Dict[str, Any]) -> Dict[str, Any]`

Guarantee keys the app's generated wire models require present.

``requiredField: true, nullable: true`` entries throw FormatException on a
*missing* key even though null is legal — older/in-progress docs stored
without them would otherwise crash the whole list parse.

### `_now() -> str`

### `_list(db: Session, user: User, kind: str, limit: int, offset: int) -> List[Dict[str, Any]]`

### `_get(db: Session, user: User, kind: str, doc_id: str) -> Dict[str, Any]`

### `_put(db: Session, user: User, kind: str, doc: Dict[str, Any]) -> Dict[str, Any]`

### `_delete(db: Session, user: User, kind: str, doc_id: str) -> None`

### `_local_owner(user: User) -> bool`

### `_browser_job(db: Session, user: User, job_id: str) -> dict`

### `_now_dt() -> datetime`

### `_parse_ts(value: str) -> datetime`

### `_decode_wal_bin(path: str) -> tuple`

framed .bin → (wav_bytes, duration_seconds).

### `_title_for(transcript: str) -> str`

Short conversation title via the chat model; falls back silently.

### `_run_sync_job(job_id: str, user_id: str, paths: List[str], started_s: Optional[float], finished_s: Optional[float], geolocation: Optional[str]) -> None`

### `_wire_message(msg_id: str, sender: str, text: str, created_at: Optional[str] = None) -> Dict[str, Any]`

Minimal ServerMessage JSON — both GeneratedMessage and
GeneratedResponseMessage only require id/created_at/sender/text/type.

### `_sse_frame(kind: str, payload: Dict[str, Any]) -> str`

### `_chat_rows(db: Session, user_id: int, session: str, limit: int, offset: int = 0) -> List[ChatRecord]`

### `_store_edge_reply(user_id, session, question, answer)`

### `async _stream_edge_reply(user_id, session, question, messages, effort)`

### `_integration_docs(db: Session, user: User) -> Dict[str, Dict[str, Any]]`

### `_proxy_files(name: str, op: str, method: str, query: str, body: bytes, endpoint: Dict[str, Any])`

Forward a file-server operation to a published endpoint on the LAN —
the hub path that lets remote clients reach devices they can't route to
directly. The brain injects the endpoint token; callers only need their
own session.
