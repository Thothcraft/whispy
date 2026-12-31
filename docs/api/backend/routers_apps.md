# `routers.apps`

<small>`routers/apps.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/apps.py)</small>

App marketplace surface: catalog/search, personas, reviews, per-app usage
and developer payouts (Stripe Connect), plus AI app generation.

App definitions, tool names and URLs are external, untrusted content rendered
back to clients, so HTML escaping and URL validation happen at this boundary
rather than in the stored documents.

## class `AppSelectOption(PydanticBaseModel)`

- **`title`** = `str`
- **`id`** = `str`

## class `AppCapabilityAction(AppSelectOption)`

- **`doc_url`** = `Optional[str]`
- **`description`** = `Optional[str]`

## class `AppCapabilityResponse(AppSelectOption)`

- **`triggers`** = `List[AppSelectOption]`
- **`actions`** = `List[AppCapabilityAction]`
- **`scopes`** = `List[AppSelectOption]`

## class `AppThumbnailUploadResponse(PydanticBaseModel)`

- **`thumbnail_url`** = `str`
- **`thumbnail_id`** = `str`

## class `AppMutationResponse(PydanticBaseModel)`

- **`status`** = `str`

## class `AppStatusMessageResponse(AppMutationResponse)`

- **`message`** = `str`

## class `AppManifestRefreshResponse(AppMutationResponse)`

- **`tools_count`** = `int`

## class `AppCreateResponse(AppMutationResponse)`

- **`app_id`** = `str`

## class `AppMigrationResponse(AppMutationResponse)`

- **`message`** = `str`

## class `McpAddServerResponse(PydanticBaseModel)`

- **`app_id`** = `str`
- **`requires_oauth`** = `bool`
- **`auth_url`** = `Optional[str]`
- **`tools_count`** = `Optional[int]`
- **`tool_names`** = `List[str]`

## class `McpAuthorizeResponse(PydanticBaseModel)`

- **`auth_url`** = `str`

## class `McpRefreshToolsResponse(PydanticBaseModel)`

- **`tools_count`** = `int`
- **`tool_names`** = `List[str]`

## class `AppTesterCheckResponse(PydanticBaseModel)`

- **`is_tester`** = `bool`

## class `UnapprovedPublicAppResponse(PydanticBaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`id`** = `Optional[str]`
- **`name`** = `Optional[str]`
- **`uid`** = `Optional[str]`
- **`private`** = `Optional[bool]`
- **`approved`** = `Optional[bool]`
- **`status`** = `Optional[str]`
- **`category`** = `Optional[str]`
- **`author`** = `Optional[str]`
- **`description`** = `Optional[str]`
- **`image`** = `Optional[str]`
- **`capabilities`** = `List[str]`

## class `AppDescriptionGenerationResponse(PydanticBaseModel)`

- **`description`** = `str`

## class `AppDescriptionEmojiGenerationResponse(PydanticBaseModel)`

- **`description`** = `str`
- **`emoji`** = `str`

## class `AppPromptsGenerationResponse(PydanticBaseModel)`

- **`prompts`** = `List[str]`

## class `AppDraftGenerationResponse(PydanticBaseModel)`

- **`name`** = `str`
- **`description`** = `str`
- **`category`** = `str`
- **`capabilities`** = `List[str]`
- **`chat_prompt`** = `Optional[str]`
- **`memory_prompt`** = `Optional[str]`

## class `AppGenerationResponse(PydanticBaseModel)`

- **`status`** = `str`
- **`app`** = `AppDraftGenerationResponse`

## class `AppIconGenerationResponse(PydanticBaseModel)`

- **`status`** = `str`
- **`icon_base64`** = `str`
- **`mime_type`** = `str`

## class `AppPaginationLinks(PydanticBaseModel)`

- **`next`** = `Optional[str]`
- **`previous`** = `Optional[str]`

## class `AppPagination(PydanticBaseModel)`

- **`total`** = `int`
- **`count`** = `int`
- **`offset`** = `int`
- **`limit`** = `int`
- **`hasNext`** = `bool`
- **`hasPrevious`** = `bool`
- **`links`** = `Optional[AppPaginationLinks]`

## class `AppCatalogGroup(PydanticBaseModel)`

- **`capability`** = `Optional[AppSelectOption]`
- **`category`** = `Optional[AppSelectOption]`
- **`data`** = `List[AppCatalogItem]`
- **`pagination`** = `Optional[AppPagination]`
- **`count`** = `Optional[int]`

## class `AppCatalogMeta(PydanticBaseModel)`

- **`capabilities`** = `List[AppSelectOption]`
- **`groupCount`** = `int`
- **`limit`** = `Optional[int]`
- **`offset`** = `Optional[int]`
- **`totalApps`** = `Optional[int]`

## class `AppCatalogResponse(PydanticBaseModel)`

- **`data`** = `List[AppCatalogItem]`
- **`pagination`** = `Optional[AppPagination]`
- **`capability`** = `Optional[AppSelectOption]`
- **`category`** = `Optional[AppSelectOption]`
- **`groups`** = `List[AppCatalogGroup]`
- **`meta`** = `Optional[AppCatalogMeta]`

## class `AppSearchFilters(PydanticBaseModel)`

- **`query`** = `Optional[str]`
- **`category`** = `Optional[str]`
- **`rating`** = `Optional[float]`
- **`capability`** = `Optional[str]`
- **`sort`** = `str`
- **`my_apps`** = `Optional[bool]`
- **`installed_apps`** = `Optional[bool]`

## class `AppSearchResponse(PydanticBaseModel)`

- **`data`** = `List[AppCatalogItem]`
- **`pagination`** = `AppPagination`
- **`filters`** = `AppSearchFilters`

## class `AppApiKeyResponse(PydanticBaseModel)`

- **`id`** = `str`
- **`label`** = `str`
- **`created_at`** = `Optional[datetime]`
- **`secret`** = `Optional[str]`

## class `PersonaMutationResponse(AppMutationResponse)`

- **`app_id`** = `str`
- **`username`** = `str`

## class `TwitterProfileResponse(PydanticBaseModel)`

- **`name`** = `str`
- **`profile`** = `str`
- **`rest_id`** = `str`
- **`avatar`** = `str`
- **`desc`** = `str`
- **`friends`** = `int`
- **`sub_count`** = `int`
- **`id`** = `str`
- **`status`** = `str`
- **`persona_id`** = `Optional[str]`
- **`persona_username`** = `Optional[str]`

## class `TwitterOwnershipVerificationResponse(PydanticBaseModel)`

- **`tweet`** = `str`
- **`verified`** = `bool`
- **`persona_id`** = `Optional[str]`

## class `TwitterInitialMessageResponse(PydanticBaseModel)`

- **`message`** = `str`

## class `ConversationSummaryAppIdsResponse(PydanticBaseModel)`

- **`app_ids`** = `List[str]`

## class `PersonaRecordResponse(App)`

- **`doc_id`** = `Optional[str]`

## class `ReviewAppRequest(PydanticBaseModel)`

- **`score`** = `float`
- **`review`** = `Optional[str]`
- **`username`** = `Optional[str]`
- **`response`** = `Optional[str]`

## class `ReplyToReviewRequest(PydanticBaseModel)`

- **`reviewer_uid`** = `str`
- **`response`** = `str`

## class `GenerateDescriptionRequest(PydanticBaseModel)`

- **`name`** = `str`
- **`description`** = `str`

## class `GenerateDescriptionEmojiRequest(PydanticBaseModel)`

- **`name`** = `str`
- **`prompt`** = `str`

## class `GenerateAppRequest(PydanticBaseModel)`

- **`prompt`** = `str`

## class `GenerateAppIconRequest(PydanticBaseModel)`

- **`name`** = `str`
- **`description`** = `str`
- **`category`** = `str`

## class `AddTesterRequest(PydanticBaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`uid`** = `str`
- **`apps`** = `List[str]`

## class `TesterAccessRequest(PydanticBaseModel)`

- **`uid`** = `str`
- **`app_id`** = `str`

## class `McpServerRequest(PydanticBaseModel)`

- **`name`** = `str`
- **`mcp_server_url`** = `str`
- **`description`** = `Optional[str]`

## Functions

### `get_apps(uid: str = Depends(auth.get_current_user_uid), include_reviews: bool = True)`

`@router.get('/v1/apps', tags=['v1'], response_model=List[AppBaseModel])`

### `get_user_enabled_apps(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/apps/enabled', tags=['v1'], response_model=List[str])`

Returns the list of app IDs the user has enabled/installed.

### `get_apps_v2(capability: str | None = Query(default=None, description='Filter by capability id'), category: str | None = Query(default=None, description='Filter by category id'), offset: int = Query(default=0, ge=0), limit: int = Query(default=20, ge=1, le=100), include_reviews: bool = Query(default=False))`

`@router.get('/v2/apps', tags=['v2'], response_model=AppCatalogResponse)`

Public omi apps, paginated by capability groups.

Notes:
- Uses approved public apps only (no private/tester apps).
- Groups: Popular, Integrations, Chat Assistants, Summary Apps, Realtime Notifications.
- Popular section is shown first.
- Always excludes persona type apps.

### `get_capability_apps_grouped_by_category(capability_id: str, include_reviews: bool = Query(default=True))`

`@router.get('/v2/apps/capability/{capability_id}/grouped', tags=['v2'], response_model=AppCatalogResponse)`

Get all apps for a specific capability, grouped by master category.

Returns apps grouped into master categories like:
- For chat: Personality Clones, Productivity & Lifestyle, Social & Entertainment
- For others: Productivity & Tools, Personal & Lifestyle, Social & Entertainment

### `search_apps(q: str | None = Query(default=None, description='Search query for app name or description'), category: str | None = Query(default=None, description='Filter by category id'), rating: float | None = Query(default=None, ge=0, le=5, description='Minimum rating filter'), capability: str | None = Query(default=None, description='Filter by capability id'), sort: str | None = Query(default=None, description='Sort order: installs, rating_asc, rating_desc, name_asc, name_desc'), my_apps: bool | None = Query(default=None, description="Filter to show only user's apps"), installed_apps: bool | None = Query(default=None, description='Filter to show only installed/enabled apps'), offset: int = Query(default=0, ge=0), limit: int = Query(default=20, ge=1, le=100), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v2/apps/search', tags=['v2'], response_model=AppSearchResponse)`

Search and filter apps with pagination.

Returns a flat list of apps matching the search and filter criteria.

### `get_approved_apps(include_reviews: bool = False)`

`@router.get('/v1/approved-apps', tags=['v1'], response_model=List[AppBaseModel])`

### `get_popular_apps_endpoint(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/apps/popular', tags=['v1'], response_model=List[AppBaseModel])`

### `create_app(app_data: str = Form(...), file: UploadFile = File(...), uid = Depends(auth.get_current_user_uid))`

`@router.post('/v1/apps', tags=['v1'], response_model=AppCreateResponse)` `@max_part_size(APP_IMAGE_MAX_PART_SIZE)`

### `async create_persona(persona_data: str = Form(...), file: UploadFile = File(...), uid = Depends(auth.get_current_user_uid))`

`@router.post('/v1/personas', tags=['v1'], response_model=PersonaMutationResponse)` `@max_part_size(APP_IMAGE_MAX_PART_SIZE)`

### `async update_persona(persona_id: str, persona_data: str = Form(...), file: UploadFile = File(None), uid = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/personas/{persona_id}', tags=['v1'], response_model=PersonaMutationResponse)` `@max_part_size(APP_IMAGE_MAX_PART_SIZE)`

### `get_persona_details(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/personas', tags=['v1'], response_model=App)`

### `async get_or_create_user_persona(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/user/persona', tags=['v1'], response_model=App)`

Get or create a user persona.

If the user already has a persona, return it.
If not, create a new one with default values.

### `update_app(app_id: str, app_data: str = Form(...), file: UploadFile = File(None), uid = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/apps/{app_id}', tags=['v1'], response_model=AppMutationResponse)` `@max_part_size(APP_IMAGE_MAX_PART_SIZE)`

### `refresh_app_manifest(app_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/apps/{app_id}/refresh-manifest', tags=['v1'], response_model=AppManifestRefreshResponse)`

Refresh chat tools manifest for an app.

Forces a fresh fetch of the manifest from the external URL, bypassing cache.
Only the app owner can refresh their app's manifest.

### `delete_app(app_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/apps/{app_id}', tags=['v1'], response_model=AppMutationResponse)`

### `get_app_details(app_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/apps/{app_id}', tags=['v1'], response_model=App)`

### `get_plugin_backup_audio(app_id: str, conversation_id: str, request: Request, authorization: str = Header(''))`

`@router.get('/v1/apps/{app_id}/backup-audio/{conversation_id}', include_in_schema=False)` `@router.head('/v1/apps/{app_id}/backup-audio/{conversation_id}', include_in_schema=False)`

Internal, conversation-scoped plugin read; never accepts a query UID.

### `get_app_categories()`

`@router.get('/v1/app-categories', tags=['v1'], response_model=List[AppSelectOption])`

### `review_app(app_id: str, data: ReviewAppRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/apps/review', tags=['v1'], response_model=AppMutationResponse)`

### `update_app_review(app_id: str, data: ReviewAppRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/apps/{app_id}/review', tags=['v1'], response_model=AppMutationResponse)`

### `reply_to_review(app_id: str, data: ReplyToReviewRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/apps/{app_id}/review/reply', tags=['v1'], response_model=AppMutationResponse)`

### `app_reviews(app_id: str)`

`@router.get('/v1/apps/{app_id}/reviews', tags=['v1'], response_model=List[AppReview])`

### `change_app_visibility(app_id: str, private: bool, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/apps/{app_id}/change-visibility', tags=['v1'], response_model=AppMutationResponse)`

### `get_notification_scopes()`

`@router.get('/v1/app/proactive-notification-scopes', tags=['v1'], response_model=List[AppSelectOption])`

### `get_app_capabilities()`

`@router.get('/v1/app-capabilities', tags=['v1'], response_model=List[AppCapabilityResponse])`

### `get_payment_plans_v1()`

`@router.get('/v1/app/payment-plans', tags=['v1'], response_model=List[AppSelectOption])`

### `get_payment_plans(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/app/plans', tags=['v1'], response_model=List[AppSelectOption])`

### `generate_description_endpoint(data: GenerateDescriptionRequest, uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.post('/v1/app/generate-description', tags=['v1'], response_model=AppDescriptionGenerationResponse)`

### `generate_description_and_emoji_endpoint(data: GenerateDescriptionEmojiRequest, uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.post('/v1/app/generate-description-emoji', tags=['v1'], response_model=AppDescriptionEmojiGenerationResponse)`

Generate an app description and representative emoji.
Used by the quick template creator feature.

### `async generate_sample_prompts_endpoint(uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'apps:generate_prompts')), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.get('/v1/app/generate-prompts', tags=['v1'], response_model=AppPromptsGenerationResponse)`

Generate sample app prompts for the AI app generator.
Uses a fast model to generate creative suggestions.

### `async generate_app_endpoint(data: GenerateAppRequest, uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.post('/v1/app/generate', tags=['v1'], response_model=AppGenerationResponse)`

Generate an app configuration from a natural language prompt.
This is an experimental feature that uses AI to create app configurations.

### `async generate_app_icon_endpoint(data: GenerateAppIconRequest, uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.post('/v1/app/generate-icon', tags=['v1'], response_model=AppIconGenerationResponse)`

Generate an app icon using AI (DALL-E).
Returns the icon as a base64 encoded PNG image.

### `async get_twitter_profile_data(handle: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/personas/twitter/profile', tags=['v1'], response_model=TwitterProfileResponse)`

### `async verify_twitter_ownership_tweet(username: str, handle: str, uid: str = Depends(auth.get_current_user_uid), persona_id: str | None = None)`

`@router.get('/v1/personas/twitter/verify-ownership', tags=['v1'], response_model=TwitterOwnershipVerificationResponse)`

### `get_twitter_initial_message(username: str, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'apps:twitter_initial_message')))`

`@router.get('/v1/personas/twitter/initial-message', tags=['v1'], response_model=TwitterInitialMessageResponse)`

### `async migrate_app_owner(old_id, source_token: Optional[str] = Body(default=None, embed=True), uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/apps/migrate-owner', tags=['v1'], response_model=AppMigrationResponse)`

### `async update_omi_persona_connected_accounts(uid: str)`

### `async add_mcp_server(data: McpServerRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/apps/mcp', tags=['v1'], response_model=McpAddServerResponse)`

Add a remote MCP server as a private app with chat tools.

1. Extracts domain from URL and fetches logo via Brandfetch / logo.dev
2. Checks for OAuth metadata at /.well-known/oauth-authorization-server
3. If OAuth required: registers client, returns auth URL for the user
4. If no OAuth: discovers tools directly, creates app immediately

### `async mcp_oauth_callback(code: str, state: str)`

`@router.get('/v1/apps/mcp/callback', tags=['v1'], response_class=HTMLResponse)`

OAuth callback for MCP server authorization.

Exchanges the authorization code for tokens, discovers tools, updates the app.
Returns an HTML success/failure page.

### `async authorize_mcp_server(app_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/apps/{app_id}/mcp/authorize', tags=['v1'], response_model=McpAuthorizeResponse)`

Issue fresh OAuth authorization for an existing MCP server registration.

Authorization state is single-use and expires, so retrying a connection needs a new
state and PKCE pair for the same registration rather than the original URL. Only the
stored code verifier changes; an earlier URL then fails its token exchange.

### `async refresh_mcp_tools(app_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/apps/{app_id}/mcp/refresh', tags=['v1'], response_model=McpRefreshToolsResponse)`

Re-discover tools from an MCP server and update the app.

### `async enable_app_endpoint(app_id: str, request: Request, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/apps/enable', response_model=AppMutationResponse)`

### `disable_app_endpoint(app_id: str, request: Request, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/apps/disable', response_model=AppMutationResponse)`

### `add_new_tester(data: AddTesterRequest, secret_key: str = Header(...))`

`@router.post('/v1/apps/tester', tags=['v1'], response_model=AppMutationResponse)`

### `add_app_access_tester(data: TesterAccessRequest, secret_key: str = Header(...))`

`@router.post('/v1/apps/tester/access', tags=['v1'], response_model=AppMutationResponse)`

### `remove_app_access_tester(data: TesterAccessRequest, secret_key: str = Header(...))`

`@router.delete('/v1/apps/tester/access', tags=['v1'], response_model=AppMutationResponse)`

### `check_is_tester(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/apps/tester/check', tags=['v1'], response_model=AppTesterCheckResponse)`

### `get_unapproved_public_apps(secret_key: str = Header(...))`

`@router.get('/v1/apps/public/unapproved', tags=['v1'], response_model=List[UnapprovedPublicAppResponse])`

### `set_app_popular(app_id: str, value: bool = Query(...), secret_key: str = Header(...))`

`@router.patch('/v1/apps/{app_id}/popular', tags=['v1'], response_model=AppMutationResponse)`

### `approve_app(app_id: str, uid: str, secret_key: str = Header(...))`

`@router.post('/v1/apps/{app_id}/approve', tags=['v1'], response_model=AppMutationResponse)`

### `reject_app(app_id: str, uid: str, secret_key: str = Header(...))`

`@router.post('/v1/apps/{app_id}/reject', tags=['v1'], response_model=AppMutationResponse)`

### `async upload_app_thumbnail_endpoint(file: UploadFile = File(...), uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/app/thumbnails', tags=['v1'], response_model=AppThumbnailUploadResponse)` `@max_part_size(APP_IMAGE_MAX_PART_SIZE)`

Upload a thumbnail image for an app.

Args:
    file: The thumbnail image file
    app_id: ID of the app to add thumbnail for
    uid: User ID from auth

Returns:
    Dict with thumbnail URL

### `delete_persona(persona_id: str, secret_key: str = Header(...))`

`@router.delete('/v1/personas/{persona_id}', tags=['v1'], response_model=AppMutationResponse)`

### `get_personas(persona_id: str, secret_key: str = Header(...))`

`@router.get('/v1/personas/{persona_id}', tags=['v1'], response_model=List[PersonaRecordResponse])`

### `create_api_key_for_app(app_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/apps/{app_id}/keys', tags=['v1'], response_model=AppApiKeyResponse)`

### `list_api_keys(app_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/apps/{app_id}/keys', tags=['v1'], response_model=List[AppApiKeyResponse])`

### `delete_api_key(app_id: str, key_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/apps/{app_id}/keys/{key_id}', tags=['v1'], response_model=AppStatusMessageResponse)`

### `get_summary_app_ids(secret_key: str = Header(...))`

`@router.get('/v1/summary-app-ids', tags=['v1'], response_model=ConversationSummaryAppIdsResponse)`

Get all conversation summary app IDs from Redis

### `add_summary_app_id(app_id: str, secret_key: str = Header(...))`

`@router.post('/v1/summary-app-ids/{app_id}', tags=['v1'], response_model=AppStatusMessageResponse)`

Add an app ID to the conversation summary apps list

### `delete_summary_app_id(app_id: str, secret_key: str = Header(...))`

`@router.delete('/v1/summary-app-ids/{app_id}', tags=['v1'], response_model=AppStatusMessageResponse)`

Remove an app ID from the conversation summary apps list

## Internal functions

### `_safe_app_from_dict(app: Optional[dict]) -> Optional[App]`

### `_write_file(path: str, data: bytes)`

Write bytes to file — offloaded to storage_executor.

### `_set_instructions_url_flag(external_integration: dict) -> None`

### `_process_chat_tools_manifest(external_integration: dict, app_dict: dict) -> dict`

Fetch and process chat tools manifest, updating and returning app_dict.

Fetches the manifest from chat_tools_manifest_url, resolves relative endpoints
to absolute URLs using app_home_url, and stores chat_messages config.

Args:
    external_integration: The external_integration dict from app data
    app_dict: The app dict to update with chat_tools and chat_messages config

Returns:
    The updated app_dict

### `_get_categories()`

### `_raw_app_matches_search_text(app: Mapping[str, object], query: str) -> bool`

Whether an unhydrated app record matches a lowercased search query.

Name *or* description — the contract the `q` parameter documents, and the same fields the
clients' offline fallback ranks over (desktop `appRanking.ts`). Matching the name alone made
the remote endpoint strictly narrower than that fallback: an app found offline by a word in
its description returned "No apps found" once the endpoint answered.

This runs before install/review enrichment and Pydantic construction so a selective query pays
those costs only for its matches. Type guards preserve the poison-record contract: malformed
legacy fields cannot crash search and will still be rejected by `App` if another field matches.

### `_name_match_tier(app: App, query: str) -> int`

Relevance tier for a search hit: 0 exact name, 1 name prefix, 2 matched elsewhere.

Mirrors `nameMatchTier` in the desktop client so both orderings agree.

### `_serialize_chat_tools_for_firestore(tools) -> list`

Serialize ChatTool objects for Firestore, converting parameters dict to JSON string.

Firestore has nesting depth limits that MCP tool schemas can exceed,
so we store the parameters field as a JSON string.

### `_setup_completed_from_response(res: httpx.Response) -> bool`

Read `is_setup_completed` from a third-party setup_completed_url response.

The body is developer-controlled, so it may be non-JSON or a JSON scalar/array
rather than the documented object. Anything that is not an object carrying a
truthy `is_setup_completed` means setup is not completed.

### `_disabled_app_install_detail(app: App, uid: str) -> str`

Explain a blocked install truthfully.

The previous copy claimed a live connectivity problem and that the developer
had been notified. Neither is checked here: `disabled` is a stored flag set
up to months earlier, and the notification went out then. Owners chased
their own healthy servers looking for a request that is never sent.
