# `routers.updates`

<small>`routers/updates.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/updates.py)</small>

**`_SERVING_SHA_RE`** = `re.compile('^[0-9a-f]{40}$')`

**`VALID_CHANNELS`** = `{'beta', 'stable'}`

**`DESKTOP_RELEASE_TAG_PATTERN`** = `re.compile('^v?\\d+\\.\\d+(?:\\.\\d+)?(?:\\+\\d+)?-(?:desktop|macos|windows|linux)(?:-(?:cm|auto))?$', re.IGNORECASE)`

**`_XML_ATTR_ENTITIES`** = `{'"': '&quot;', "'": '&apos;'}`

**`BETA_IDENTITY_SPARKLE_ASSET`** = `'Omi.Beta.zip'`

**`BETA_IDENTITY_DMG_ASSET`** = `'omi-beta.dmg'`


## class `DesktopUpdatePolicyResponse(BaseModel)`

Server-controlled desktop update banner policy.

- **`id`** = `str`
- **`active`** = `bool`
- **`severity`** = `str`
- **`maximum_build_number`** = `Optional[int]`
- **`latest_build_number`** = `Optional[int]`
- **`title`** = `Optional[str]`
- **`message`** = `Optional[str]`
- **`cta_text`** = `str`
- **`download_url`** = `str`
- **`can_dismiss`** = `bool`
- **`platforms`** = `Optional[List[str]]`

## class `DesktopWindowsUpdateFeedResponse(BaseModel)`

Platform-scoped electron-updater feed selected by the backend.

- **`requested_channel`** = `Literal['beta', 'stable']`
- **`served_channel`** = `Literal['beta', 'stable']`
- **`version`** = `str`
- **`feed_url`** = `str`

## class `ClearCacheResponse(BaseModel)`

Ack for clearing the desktop releases cache.

- **`success`** = `bool`
- **`message`** = `str`

## class `DesktopBackendServingObservation(BaseModel)`

Live desktop-backend identity observed at pointer transition time.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`release_sha`** = `Optional[str]`
- **`release_channel`** = `Optional[str]`
- **`chat_contract_version`** = `Optional[str]`
- **`health_url`** = `str`

**Internal methods**

### `_desktop_release_sha(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('release_sha')` `@classmethod`

## class `ApiBackendServingObservation(BaseModel)`

Live shared Python backend identity observed at pointer transition time.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`release_sha`** = `Optional[str]`
- **`health_url`** = `str`

**Internal methods**

### `_api_release_sha(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('release_sha')` `@classmethod`

## class `ServingBackendsObservation(BaseModel)`

Provenance for the backends that were serving when a pointer moved.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`desktop_backend`** = `DesktopBackendServingObservation`
- **`api_backend`** = `ApiBackendServingObservation`
- **`captured_at`** = `str`

**Internal methods**

### `_captured_at_utc(cls, value: str) -> str`

`@field_validator('captured_at')` `@classmethod`

## class `DesktopChannelPromotionRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`platform`** = `str`
- **`channel`** = `str`
- **`release_id`** = `str`
- **`expected_generation`** = `Optional[int]`
- **`expected_current_release_id`** = `Optional[str]`
- **`operation`** = `Literal['promote', 'repoint']`
- **`serving_backends`** = `Optional[ServingBackendsObservation]`

## class `BetaCandidatePromotionRequest(BaseModel)`

The caller can name one immutable macOS candidate and nothing else.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`tag`** = `str`

## class `BetaAdmissionControlRequest(BaseModel)`

The operator can pause/resume only the one server-owned Beta fence.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`promotion_enabled`** = `StrictBool`

## class `BetaBreakglassRequest(BaseModel)`

Bound incident evidence and CAS inputs for one macOS Beta emergency.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`operation`** = `Literal['rollback', 'rollout']`
- **`current_release_id`** = `str`
- **`target_release_id`** = `str`
- **`expected_generation`** = `int`
- **`actor`** = `str`
- **`reason`** = `str`
- **`incident_url`** = `str`
- **`request_id`** = `str`
- **`normal_path_unavailable`** = `Optional[str]`

## class `DesktopPreviewPublishRequest(BaseModel)`

Immutable metadata for a signed desktop preview artifact.

- **`slug`** = `str`
- **`source_sha`** = `str`
- **`dmg_url`** = `str`
- **`dmg_sha256`** = `str`
- **`app_name`** = `str`
- **`bundle_id`** = `str`
- **`url_scheme`** = `str`
- **`built_at`** = `str`
- **`signer`** = `str`
- **`notarization`** = `str`
- **`notes`** = `Optional[str]`
- **`backend_url`** = `Optional[str]`
- **`expected_generation`** = `Optional[int]`

## class `DesktopPreviewDelistRequest(BaseModel)`

Compare-and-delete request for a mutable preview landing-page pointer.

- **`expected_generation`** = `int`

## Functions

### `async get_desktop_appcast_xml(platform: str = Query(default='macos', pattern='^(macos|windows|linux)$'), identity: str = Query(default='stable', pattern='^(stable|beta)$'))`

`@router.get('/v2/desktop/appcast.xml')`

Sparkle appcast XML endpoint for desktop auto-updates.

identity=beta is requested only by the separately-installable "Omi Beta" app
(its SUFeedURL carries the parameter): it gets beta-channel items only, with
beta-identity enclosures, so Sparkle can never replace it with a
stable-identity bundle.

The default (stable-identity) feed serves only the stable channel. Stable.app
must not Sparkle-install beta-channel Omi.zip builds; that leftover path left
the same bundle on production APIs with newer Swift. Old Stable clients that
still request Sparkle channel=beta therefore freeze until macos-stable
surpasses their build.

### `async download_latest_desktop_release(platform: str = Query(default='macos', pattern='^(macos|windows|linux)$'), channel: str = Query(default='stable', pattern='^(beta|stable)$'), identity: Optional[str] = Query(default=None, pattern='^(stable|beta)$'))`

`@router.get('/v2/desktop/download/latest')`

Serve the latest desktop release installer as an auto-download landing page.
Both channels resolve only from their explicit channel pointer or the same
channel in the legacy release metadata; the requested channel is strict
(404 when empty — QA/tooling contract).
Defaults to stable channel (for macos.omi.me). Use channel=beta for QA.
identity selects which installer that channel serves: identity=beta is the
separately-installable "Omi Beta" DMG that runs side-by-side with stable.
When identity is absent it follows the channel (channel=beta alone serves
the beta-identity DMG — the macos.omi.me/beta redirect contract); pass
identity explicitly to request the cross product.

### `async download_beta_desktop_release(platform: str = Query(default='macos', pattern='^(macos|windows|linux)$'))`

`@router.get('/v2/desktop/download/beta')`

Serve the latest beta release as an auto-download landing page.
Legacy convenience route: macos.omi.me/beta now redirects straight to
/v2/desktop/download/latest?channel=beta (URL-map urlRedirect.pathRedirect
does carry query params); kept for old shared links. Serves the
side-by-side Omi Beta identity once a live beta release ships it.

### `async get_windows_desktop_update_feed(response: Response, channel: str = Query(default='stable', pattern='^(beta|stable)$'))`

`@router.get('/v2/desktop/update-feed/windows', response_model=DesktopWindowsUpdateFeedResponse)`

Resolve one immutable, platform-scoped electron-updater feed.

The GitHub provider's repository-wide ``/releases/latest`` endpoint can
select a macOS release in this multi-platform repository. Windows clients
use this endpoint first, then point the generic provider at the selected
release directory. Stable never falls through to beta. Beta may fall back
to stable while the prerelease slot is empty after a promotion.

### `async download_windows_desktop_release(channel: str = Query(default='stable', pattern='^(beta|stable)$'))`

`@router.get('/v2/desktop/download/windows')`

Serve the latest Windows release as an auto-download landing page.

Public-link endpoint behind windows.omi.me (stable) and windows.omi.me/beta
(channel=beta). Unlike /v2/desktop/download/latest, an empty requested
channel falls back to the other one: the Windows beta slot empties every
time a prerelease is promoted to stable (channel = GitHub release state),
and a shared public link must keep serving an installer through that
window. The landing page always shows the channel actually served.

### `async download_current_desktop_preview(slug: str)`

`@router.get('/v2/desktop/previews/{slug}')`

Serve a public landing page for the current approved preview of one slug.

### `async download_immutable_desktop_preview(slug: str, source_sha: str)`

`@router.get('/v2/desktop/previews/{slug}/{source_sha}')`

Serve a public landing page for one immutable approved preview artifact.

### `async publish_desktop_preview(request: DesktopPreviewPublishRequest, secret_key: str = Header(...))`

`@router.post('/v2/desktop/previews/publish', status_code=201)`

Register a preview artifact without touching normal desktop release state.

### `async delist_desktop_preview(slug: str, request: DesktopPreviewDelistRequest, secret_key: str = Header(...))`

`@router.delete('/v2/desktop/previews/{slug}')`

Remove only a slug's mutable landing-page pointer, retaining immutable artifacts.

### `get_desktop_update_policy_endpoint(platform: str = Query(default='macos', pattern='^(macos|windows|linux)$'), current_build: Optional[int] = Query(default=None, ge=0))`

`@router.get('/v2/desktop/update-policy', response_model=DesktopUpdatePolicyResponse)`

Server-controlled desktop update banner policy.

Defaults to inactive when the Firestore document is missing. Configure
``desktop_update_policy/current`` to show a dismissible banner or a required
manual-update prompt to future desktop clients.

### `clear_desktop_cache(secret_key: str = Header(...))`

`@router.post('/v2/desktop/clear-cache', response_model=ClearCacheResponse)`

Clear the GitHub releases cache for desktop updates.
This forces the next appcast.xml request to fetch fresh data from GitHub.
Last-known-good entries are deliberately preserved for incident recovery.

### `async register_desktop_release(request: Dict[str, Any], secret_key: str = Header(...))`

`@router.post('/v2/desktop/releases', status_code=201)`

Register an immutable release manifest without making it user-visible.

### `async promote_beta_candidate(request: BetaCandidatePromotionRequest, authorization: str | None = Header(default=None))`

`@router.post('/v2/desktop/beta/promote-candidate')`

Authenticate, independently admit, then atomically advance macOS Beta only.

### `async mutate_broken_beta(request: BetaBreakglassRequest, secret_key: str = Header(...))`

`@router.post('/v2/desktop/beta/breakglass')`

Rollback or emergency-roll-forward only the hard-coded macOS Beta pointer.

### `async reserve_beta_candidate_endpoint(request: BetaCandidatePromotionRequest, authorization: str | None = Header(default=None))`

`@router.post('/v2/desktop/beta/candidates/reserve')`

Fence an immutable candidate before GitHub makes it canonical.

### `async set_beta_admission(request: BetaAdmissionControlRequest, secret_key: str | None = Header(default=None))`

`@router.put('/v2/desktop/beta/admission')`

Allow only ADMIN_KEY operators to pause or resume the Beta fence.

### `async get_desktop_release_manifest(release_id: str, secret_key: str = Header(...))`

`@router.get('/v2/desktop/releases/{release_id}')`

Return the retained manifest used for a pointer transition, not GitHub metadata.

### `async promote_desktop_channel(request: DesktopChannelPromotionRequest, secret_key: str = Header(...))`

`@router.post('/v2/desktop/channels/promote')`

Atomically advance or repoint one explicit qualified channel pointer.

## Internal functions

### `_sanitize_update_error(exc: ValueError) -> str`

Sanitize internal ValueError strings to prevent API state leaks.

### `_xml_attr(value: str) -> str`

Escape a string for use inside XML double-quoted attributes.

### `_parse_desktop_version(tag_name: str) -> Optional[Dict[str, str]]`

Parse desktop version from tag name.
Expected format: v1.0.77+464-desktop-cm or v1.0.77+464-macos-cm or v1.0.77+464-desktop-auto or v0.6.4+6004-macos
The patch component is optional (newer tags use 2-component versions, e.g. v11.0+11000-macos);
it defaults to "0" when absent. The +build component is optional for
Windows only (desktop_windows_release.yml tags v1.2.0-windows with no
build); every other platform's grammar still requires it.
Returns dict with version info or None if invalid.

### `_parse_changelog_to_changes(changelog: List[str], release_body: str) -> List[Dict[str, str]]`

Parse changelog into desktop_updater changes format.

Args:
    changelog: List of changelog items from KEY_VALUE_START section
    release_body: Full release body for fallback parsing

Returns:
    List of change objects with type and message

### `_get_sparkle_zip_download_url(release: Dict) -> Optional[str]`

Get the Sparkle ZIP download URL from GitHub release assets.

### `_get_dmg_download_url(release: Dict) -> Optional[str]`

Get only the canonical lowercase ``omi.dmg`` installer URL.

The release contract is case-sensitive.  Legacy names (including Omi Beta
and arbitrary ``*.dmg`` assets) are deliberately ignored for both beta and
stable fallback routes.

### `_get_asset_download_url(release: Dict, names: set) -> Optional[str]`

### `async _find_desktop_release_by_tag(tag_name: str) -> Optional[Dict]`

Raw GitHub release by tag, without the isLive filter.

Pointer entries fabricate their asset list, so beta-identity asset lookups
need the underlying release; the pointer itself already authorizes liveness.

### `async _resolve_beta_identity_enclosure(entry: Dict) -> Optional[tuple]`

(download_url, ed_signature) of the Omi Beta artifact for this entry's release.

None when the release predates the dual-identity pipeline — the item is then
omitted from the beta feed rather than served with a stable-identity artifact.

### `async _resolve_beta_identity_dmg(entry: Dict) -> Optional[str]`

Beta-identity DMG URL for this entry's release, or None when it predates
the dual-identity pipeline.

### `_get_windows_installer_download_url(release: Dict) -> Optional[str]`

Get only the canonical lowercase ``thothcraft-setup.exe`` installer URL.

Mirrors the case-sensitive macOS ``omi.dmg`` contract: versioned or
otherwise-named ``*.exe`` assets are deliberately ignored.
desktop_windows_release.yml uploads this canonical copy next to the
versioned installer.

### `_get_windows_update_feed_url(release: Dict) -> Optional[str]`

Return the immutable GitHub directory containing one Windows latest.yml.

### `_get_installer_download_url(release: Dict, platform: str) -> Optional[str]`

Resolve the manual-download installer asset for one platform.

### `async _get_legacy_live_desktop_releases(platform: str) -> List[Dict]`

Fetch and filter live desktop releases for a given platform.
Returns list of releases sorted by published date (newest first).
Each entry includes release, version_info, metadata (KEY_VALUE_START fields),
and channel (beta or stable).

### `_pointer_release_to_entry(release: Dict[str, Any], channel: str, source: str) -> Dict[str, Any]`

### `_reconciliation_sample_rate() -> float`

### `_newest_release_by_channel(entries: List[Dict]) -> Dict[str, Dict]`

### `_record_pointer_mismatches(platform: str, pointer_entries: List[Dict], legacy_entries: List[Dict]) -> None`

### `async _get_live_desktop_releases(platform: str) -> List[Dict]`

Resolve explicit pointers first, then exact-channel legacy releases.

A validated pointer LKG is used before the legacy GitHub scan. Stable never
falls through to beta. Set DESKTOP_UPDATE_POINTERS_MODE=legacy as a kill
switch while the dual-path rollout is being observed.

### `_pick_installer_entry(desktop_releases: List[Dict], platform: str, channel: str) -> Optional[Tuple[Dict, str]]`

Newest entry in one channel that carries a resolvable installer asset.

### `_pick_windows_update_feed_entry(entries: List[Dict], channel: str) -> Optional[Tuple[Dict, str]]`

Pick the newest release in one channel that carries updater metadata.

### `_preview_download_landing_html(manifest: Dict[str, Any]) -> str`

Render a public preview landing page from already-validated metadata.

The registry still treats notes and app identity as untrusted text because
they originate with a CI payload. Escape every dynamic HTML value rather
than relying on the publisher's credentials as an XSS boundary.

### `_format_changelog_html(changes: List[Dict[str, str]]) -> str`

Format changelog as HTML for Sparkle appcast

### `_generate_appcast_xml(items: List[Dict], platform: str) -> str`

Generate Sparkle 2.0 appcast XML with channel support.
Stable items get no <sparkle:channel> tag (Sparkle default).
Beta items get <sparkle:channel>beta</sparkle:channel>.

### `_preview_landing_response(result: Dict[str, Any]) -> HTMLResponse`

### `_verify_admin_key(secret_key: str) -> None`

Constant-time ADMIN_KEY check for the privileged release/cache routes.

Fails closed: an empty or unset configured ``ADMIN_KEY`` never authenticates,
and an empty presented ``secret_key`` never authenticates — a bare
``secret_key != os.getenv('ADMIN_KEY')`` would pass when both are empty and
leaks the key via a non-constant-time ``!=`` comparison.

### `_has_preview_publish_authorization(secret_key: str) -> bool`

Require a preview-only secret and fail closed when it is not configured.

### `_has_beta_promotion_authorization(authorization: str | None) -> bool`

Keep the shared capability fail-closed and limited to this one route.
