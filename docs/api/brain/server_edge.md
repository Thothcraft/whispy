# `server.edge`

<small>`server/edge.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/edge.py)</small>

Local Brain entrypoint for persistent desktop, phone, and fleet APIs.

**`_CLAIM_MAX_TTL`** = `300`

**`_SSH_TARGETS_FILE`** = `'ssh-targets.json'`

**`_KNOWN_HOSTS_FILE`** = `'known_hosts'`


## class `SessionRequest(BaseModel)`

- **`secret`** = `str`

## class `WearableClaimRow(Base)`

Single-connection wearables (the watch) can be held by exactly one
central. The phone asserts a short-lived claim while it wants the link;
brainlink yields while any fresh phone claim exists and reclaims when it
expires — phone when present, brain when away.

- **`device`** = `Column(String(255), primary_key=True)`
- **`holder`** = `Column(String(64), nullable=False)`
- **`expires_at`** = `Column(DateTime(timezone=True), nullable=False)`

## class `WearableClaimRequest(BaseModel)`

- **`device`** = `str`
- **`holder`** = `str`
- **`ttl_s`** = `int`

## class `SpeechRequest(BaseModel)`

- **`text`** = `str`

## class `SshTargetBody(BaseModel)`

- **`ssh_user`** = `str`
- **`addresses`** = `list[str]`
- **`port`** = `int`
- **`device_name`** = `str`
- **`host_public_keys`** = `list[str]`

## Functions

### `owner(db: Session) -> User`

### `async lifespan(_app)`

`@asynccontextmanager`

### `health(db: Session = Depends(get_db))`

`@app.api_route('/v1/health', methods=['GET', 'HEAD'])`

### `session(request: SessionRequest, response: Response, db: Session = Depends(get_db))`

`@app.post('/v1/edge/session')`

### `local_owner(user: User = Depends(get_current_user)) -> User`

### `edge_account(user: User = Depends(local_owner))`

`@app.get('/v1/edge/account')`

### `pairing_code()`

`@app.get('/v1/edge/pairing-code')`

LAN-scoped onboarding bootstrap for headless edge Brains.

The cloud uplink writes its current 8-character claim code to the shared
data volume. The app reads it over the local network during onboarding and
pre-fills the claim — no display, no typing. The code rotates every
~10 minutes until the owner claims it; once paired this endpoint reports
only the device id (the code is gone). LAN-reachable only by deployment —
never expose this port publicly.

### `compute_link(user: User = Depends(local_owner))`

`@app.get('/v1/local/compute-link')`

Sense+compute link state written by the thoth-brainlink daemon:
this headless box's BLE commissioning state and the room1 sense
node that owns it. No daemon yet -> unprovisioned.

### `wearable_claim(request: WearableClaimRequest, user: User = Depends(local_owner), db: Session = Depends(get_db))`

`@app.post('/v1/wearables/claim')`

### `async wearable_claims(request: Request, db: Session = Depends(get_db))`

`@app.get('/v1/wearables/claims')`

Active claims. The collector credential (brainlink) or the owner's
bearer token — same credential split as the timeline ingest.

### `async bounded_body(request: Request, limit: int) -> bytes`

### `async transcribe(request: Request, user: User = Depends(local_owner), db: Session = Depends(get_db))`

`@app.post('/v1/edge/transcribe')`

### `audio_capture(capture_id: str, user: User = Depends(local_owner))`

`@app.get('/v1/edge/audio/{capture_id}')`

### `speak(request: SpeechRequest, _user: User = Depends(local_owner))`

`@app.post('/v1/edge/speak')`

### `async screenshot(request: Request, user: User = Depends(local_owner), db: Session = Depends(get_db))`

`@app.post('/v1/edge/screenshots', status_code=201)`

### `read_screenshot(capture_id: uuid.UUID, user: User = Depends(local_owner))`

`@app.get('/v1/edge/screenshots/{capture_id}')`

### `async screen_ocr(request: Request, _user: User = Depends(local_owner))`

`@app.post('/v1/edge/screen/ocr')`

### `edge_ssh_public_key(user: User = Depends(local_owner))`

`@app.get('/v1/edge/ssh-public-key')`

The brain's SSH public key — signed-in desktops install it so the brain
can reach them over SSH for remote automation.

### `register_ssh_target(body: SshTargetBody, user: User = Depends(local_owner))`

`@app.post('/v1/edge/devices/ssh', status_code=201)`

Desktop reports an SSH endpoint it enabled for the brain.

### `list_ssh_targets(user: User = Depends(local_owner))`

`@app.get('/v1/edge/devices/ssh')`

## Internal functions

### `_capture_dir(user: User, *parts: str) -> Path`

### `_prune_audio(user: User) -> None`

Keep raw recordings for THOTH_AUDIO_RETENTION_DAYS (default 7).

### `_ssh_state_dir() -> Path`

### `_brain_keypair() -> tuple[Path, Path]`

Generate the brain's ed25519 keypair once; return (private, public).

### `_write_known_hosts(targets: dict) -> None`

Pin every registered host key for its reported addresses — the brain
then ssh's with StrictHostKeyChecking=yes and no trust-on-first-use.
