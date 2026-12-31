# `utils.apps`

<small>`utils/apps.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/apps.py)</small>

**`_PAID_APP_RENEWAL_GRACE_SECONDS`** = `60 * 60 * 24`


## Functions

### `active_app_creator_records(records)`

Filter cached or fresh marketplace records against deletion authority.

### `validate_app_endpoints_for_reenable(app_dict: Dict[str, Any], update_dict: Dict[str, Any], app_id: str) -> None`

Validate all configured endpoints before allowing a disabled app to be re-enabled.

Raises HTTPException(400) if any endpoint is unreachable or unhealthy.

### `is_tester(uid: str) -> bool`

### `can_tester_access_app(uid: str, app_id: str) -> bool`

### `add_tester(data: Dict[str, Any]) -> None`

### `remove_tester(uid: str) -> None`

### `add_app_access_for_tester(app_id: str, uid: str) -> None`

### `remove_app_access_for_tester(app_id: str, uid: str) -> None`

### `weighted_rating(app: App) -> float`

### `compute_app_score(app: App) -> float`

Compute app ranking score using the formula:
score = ((rating_avg / 5) ** 2) * log(1 + rating_count) * sqrt(log(1 + installs))

- Power of 2 on rating makes ratings below 3.0 fall steeply
- sqrt on installs reduces dependence on install count

Rating factor with power of 2:
  5.0 -> 1.0, 4.0 -> 0.64, 3.0 -> 0.36, 2.0 -> 0.16, 1.0 -> 0.04

### `invalidate_popular_apps_cache() -> None`

Invalidate the popular apps cache across all backend instances.

### `get_popular_apps() -> List[App]`

### `get_available_apps(uid: str, include_reviews: bool = False) -> List[App]`

### `get_available_app_model_by_id(app_id: str, uid: str | None) -> Optional[App]`

`get_available_app_by_id` as a validated App model.

This is the same availability authority the set-preferred-app route uses
(routers/users.py), for readers that must honor what that route admitted
rather than re-deciding availability with a different check (#10074).

### `get_available_app_by_id(app_id: str, uid: str | None) -> Dict[str, Any] | None`

### `get_available_app_by_id_with_reviews(app_id: str, uid: str | None) -> Dict[str, Any] | None`

### `get_public_unapproved_apps(uid: str) -> List[Dict[str, Any]]`

### `get_private_apps(uid: str) -> List[Dict[str, Any]]`

### `invalidate_approved_apps_cache() -> None`

Invalidate the approved apps cache across all backend instances (local memory, Redis, and pub/sub).

### `get_approved_available_apps(include_reviews: bool = False) -> list[App]`

### `set_app_review(app_id: str, uid: str, review: Dict[str, Any]) -> Dict[str, str]`

### `get_app_usage_count(app_id: str) -> int`

### `get_app_money_made_amount(app_id: str) -> float`

### `get_app_usage_history(app_id: str) -> List[Dict[str, Any]]`

### `get_app_money_made(app_id: str) -> dict[str, int | float]`

### `upsert_app_payment_link(app_id: str, is_paid_app: bool, price: Any, payment_plan: str, uid: str, previous_price: float | None = None)`

### `get_is_user_paid_app(app_id: str, uid: str)`

### `is_permit_payment_plan_get(uid: str)`

### `paid_app(app_id: str, uid: str, current_period_end: Optional[int] = None)`

### `set_user_app_sub_customer_id(app_id: str, uid: str, customer_id: str)`

### `find_app_subscription(app_id: str, uid: str, status_filter: str = 'all') -> Dict[str, Any] | None`

Find a user's subscription for a specific app using cached customer ID or metadata search.

Args:
    app_id: The app ID to search for
    uid: The user ID
    status_filter: Stripe subscription status filter ('all', 'active', etc.)

Returns:
    Dictionary representation of the subscription or None if not found

### `is_audio_bytes_app_enabled(uid: str)`

### `get_persona_by_uid(uid: str)`

### `get_omi_personas_by_uid(uid: str)`

### `async generate_persona_prompt(uid: str, persona: Dict[str, Any])`

Generate a persona prompt based on user memories and conversations.

### `generate_persona_desc(uid: str, persona_name: str)`

Generate a persona description based on user memories.

### `update_personas_async(uid: str)`

### `async update_persona_prompt(persona: Dict[str, Any])`

Update a persona's chat prompt with latest memories and conversations.

### `increment_username(username: str) -> str`

### `generate_api_key() -> Tuple[str, str, str]`

### `verify_api_key(app_id: str, api_key: str) -> bool`

### `app_has_action(app: Optional[Dict[str, Any]], action_name: str) -> bool`

Check if an app has a specific action capability.

### `app_can_create_memories(app: Optional[Dict[str, Any]]) -> bool`

Check if an app can create memories (facts).

### `app_can_read_memories(app: Optional[Dict[str, Any]]) -> bool`

Check if an app can read memories (facts).

### `app_can_read_conversations(app: Optional[Dict[str, Any]]) -> bool`

Check if an app can read conversations.

### `app_can_create_conversation(app: Optional[Dict[str, Any]]) -> bool`

Check if an app can create a conversation.

### `is_user_app_enabled(uid: str, app_id: str) -> bool`

Check if a specific app is enabled for the user based on Redis cache.

### `normalize_app_numeric_fields(app_dict: Dict[str, Any]) -> Dict[str, Any]`

Ensure numeric fields that clients expect as float are emitted as float.

### `sort_apps_by_installs_only(apps: List[App]) -> List[App]`

Sort apps by install count only (no score calculation).

### `sort_apps_by_installs(apps: List[App]) -> List[App]`

Sort apps by computed score in descending order, breaking ties by install count.

Score formula: ((rating_avg / 5) ** 2) * log(1 + rating_count) * sqrt(log(1 + installs))
This balances review quality, review quantity, and popularity.

### `paginate_apps(apps: List[App], offset: int, limit: int) -> List[App]`

Apply pagination to apps list.

### `build_pagination_metadata(total: int, offset: int, limit: int, category: Optional[str] = None) -> Dict[str, Any]`

Build pagination metadata for API response.

### `get_capabilities_list() -> List[Dict[str, Any]]`

Get the list of app capabilities for grouping.

### `group_apps_by_capability(apps: List[App], capabilities: List[Dict[str, Any]]) -> Dict[str, List[App]]`

Group apps by capability with enhanced filtering rules.

Groups:
- popular: Apps marked as is_popular (sorted by installs)
- proactive_notification: Apps with proactive_notification OR simple integrations
- external_integration: Apps with external_integration AND auth_steps
- chat: Apps with chat (excluding those with external_integration+auth_steps)
- memories: Apps with memories but no chat (excluding those with external_integration+auth_steps)

Popular apps are excluded from other sections.
Notification/simple integration apps are excluded from other sections.

### `filter_apps_by_capability(apps: List[App], capability: str) -> List[App]`

Filter apps by capability with enhanced filtering rules.

Note: Unlike group_apps_by_capability (used for main apps page), this does NOT exclude
popular apps - they should appear on individual capability pages if they match.

### `build_capability_groups_response(grouped_apps: Dict[str, List[App]], capabilities: List[Dict[str, Any]], offset: int, limit: int) -> List[Dict[str, Any]]`

Build the groups response for v2/apps endpoint grouped by capability.

### `get_master_category_mapping(capability_id: str) -> Dict[str, str]`

Get master category mapping for a capability.

### `get_master_categories_list(capability_id: str) -> List[Dict[str, str]]`

Get master categories list for a capability.

### `group_capability_apps_by_category(apps: List[App], capability_id: str) -> Dict[str, List[App]]`

Group apps within a capability by master category.

### `build_capability_category_groups_response(grouped_apps: Dict[str, List[App]], capability_id: str) -> List[Dict[str, Any]]`

Build response for capability apps grouped by category.

### `fetch_app_chat_tools_from_manifest(manifest_url: str, timeout: int = 10, force_refresh: bool = False) -> Dict[str, Any] | None`

Fetch chat tools definitions from an app's manifest endpoint.

The manifest endpoint should return a JSON object with a 'tools' array containing
tool definitions with: name, description, endpoint, method, parameters, auth_required, status_message.

Implements caching with 2-hour TTL to reduce external requests.

Args:
    manifest_url: Full URL to the manifest endpoint (e.g., https://my-app.com/.well-known/omi-tools.json)
    timeout: Request timeout in seconds
    force_refresh: If True, bypass cache and fetch fresh data

Returns:
    Dict with 'tools' (list) and 'proactive_messages_enabled' (bool), or None if fetch fails

Example manifest response:
{
    "tools": [
        {
            "name": "add_to_playlist",
            "description": "Add a song to a Spotify playlist",
            "endpoint": "/tools/add_to_playlist",
            "method": "POST",
            "parameters": {
                "properties": {
                    "song_name": {"type": "string", "description": "Name of the song"},
                    "artist_name": {"type": "string", "description": "Artist name"}
                },
                "required": ["song_name"]
            },
            "auth_required": true,
            "status_message": "Adding to playlist..."
        }
    ],
    "proactive_messages": {
        "enabled": true
    }
}

### `app_can_read_tasks(app: Optional[Dict[str, Any]]) -> bool`

Check if an app can read tasks.

## Internal functions

### `_records_with_ids(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

Drop marketplace records with no id, logging how many were skipped.

`_safe_build_app` already skips a record the `App` model rejects, but every list builder reads
`app['id']` first — to batch the installs and reviews lookups, and again per app — on the raw
dicts the Redis cache hands back. That is upstream of any model construction, so one legacy
document without an id raises KeyError out of a builder that is cached and shared across users.

### `_safe_build_app(app_dict: dict[str, Any]) -> Optional[App]`

Build an App from a raw marketplace record, skipping (not raising on) a malformed one.

The marketplace list builders are shared and Redis/process-cached across all users, so one
legacy or malformed app document must not 500 the whole listing for everyone. Returns None
for a record that fails validation, logging the app id and the offending field names only.

### `_invalidate_tester_cache(uid: str) -> None`

Invalidate tester-related caches after mutation.

### `_clamp_review_score(score: Any) -> float`

### `_safe_usage_history_items(usage: List[Dict[str, Any]], app_id: str) -> List[UsageHistoryItem]`

Build UsageHistoryItem records from raw usage docs, skipping (not raising on) a malformed one.

get_app_usage_history / get_app_money_made are Redis/process-cached and shared, so one legacy or
malformed usage document (a bad type enum, a missing timestamp) must not 500 the whole enrichment.

### `_persona_gate_zone(uid: str)`

Resolved lazily: database.notifications reaches for Firestore symbols at import time.

### `_app_has_auth_steps(app: App) -> bool`

Check if app has external_integration with auth_steps.

### `_is_notification_app(app: App) -> bool`

Check if app is a notification/simple integration app.

Returns True for:
- Apps with proactive_notification capability
- Simple integrations (external_integration without auth_steps, chat, or memories)

### `_get_app_capability(app: App) -> str | None`

Determine which capability section an app belongs to.

Returns the capability id or None if the app doesn't match any section.
Priority order: external_integration (with auth) > chat > memories > proactive_notification

### `_validate_tool_definition(tool: Dict[str, Any]) -> Dict[str, Any] | None`

Validate and normalize a single tool definition from the manifest.

Required fields: name, description, endpoint
Optional fields: method, parameters, auth_required, status_message

Returns normalized tool dict or None if invalid.
