# `database.apps`

<small>`database/apps.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/apps.py)</small>

**`PUBLIC_APPROVED_APPS_CACHE_KEY`** = `'get_public_approved_apps_data'`


## Functions

### `get_app_by_id_db(app_id: str) -> Optional[Dict[str, Any]]`

### `get_audio_apps_count(app_ids: List[str]) -> int`

### `get_private_apps_db(uid: str) -> List[Dict[str, Any]]`

### `get_unapproved_public_apps_db() -> List[Dict[str, Any]]`

### `get_public_approved_apps_db() -> List[Dict[str, Any]]`

### `get_public_approved_apps_cached_db() -> List[Dict[str, Any]]`

The approved+public app set, read through the marketplace's shared 10-minute Redis cache.

Same key, TTL, reduction and invalidation as `utils.apps.get_approved_available_apps`, so a
reader here can never serve a staler view than the list the user just came from.

### `get_popular_apps_db() -> List[Dict[str, Any]]`

### `set_app_popular_db(app_id: str, popular: bool) -> None`

### `search_apps_db(uid: str, category: str | None = None, capability: str | None = None, my_apps: bool = False, installed_apps: bool = False, enabled_app_ids: List[str] | None = None) -> List[Dict[str, Any]]`

Optimized search function that applies filters at database level.
Uses smart filter ordering to minimize data fetched from Firestore.

Note: Rating filter is NOT applied here as rating_avg is calculated from Redis,
not stored in Firestore. Apply rating filter after fetching from DB.

Args:
    uid: User ID for private apps and filtering
    category: Filter by category ID
    capability: Filter by capability ID
    my_apps: Only return user's own apps
    installed_apps: Only return user's enabled apps
    enabled_app_ids: Pre-fetched list of enabled app IDs (for installed_apps filter)

Returns:
    List of app dictionaries matching the filters

### `get_public_unapproved_apps_db(uid: str) -> List[Dict[str, Any]]`

### `get_apps_for_tester_db(uid: str) -> List[Dict[str, Any]]`

### `add_app_to_db(app_data: Dict[str, Any]) -> None`

### `upsert_app_to_db(app_data: Dict[str, Any]) -> None`

### `set_mcp_code_verifier(app_id: str, code_verifier: str, *, firestore_client: Any = None) -> None`

Rotate only the pending PKCE verifier of an MCP app.

A field-path update leaves every other stored OAuth value (for example tokens a
concurrent callback has just saved) untouched, unlike replacing the token map.

### `complete_mcp_oauth_authorization(app_id: str, uid: str, oauth_tokens: Dict[str, Any], server_url: str, chat_tools: List[Dict[str, Any]], *, firestore_client: Any = None) -> bool`

Commit a callback only while its owner and PKCE attempt are still current.

Provider exchange/discovery run outside Firestore. A retry may rotate the
verifier during either await; an ordinary snapshot write would restore the
old verifier or overwrite a newer callback's credentials. The transaction
fences that commit without holding a database lock during provider IO.

### `update_app_in_db(app_data: Dict[str, Any]) -> None`

### `delete_app_from_db(app_id: str) -> None`

### `update_app_visibility_in_db(app_id: str, private: bool) -> None`

### `change_app_approval_status(app_id: str, approved: bool) -> None`

### `get_app_usage_history_db(app_id: str) -> List[Dict[str, Any]]`

### `get_app_memory_created_integration_usage_count_db(app_id: str) -> Any`

### `get_app_memory_prompt_usage_count_db(app_id: str) -> Any`

### `get_app_chat_message_sent_usage_count_db(app_id: str) -> Any`

### `get_app_usage_count_db(app_id: str) -> Any`

### `set_app_review_in_db(app_id: str, uid: str, review: Dict[str, Any]) -> None`

### `add_tester_db(data: Dict[str, Any]) -> None`

### `add_app_access_for_tester_db(app_id: str, uid: str) -> None`

### `remove_app_access_for_tester_db(app_id: str, uid: str) -> None`

### `remove_tester_db(uid: str) -> None`

### `can_tester_access_app_db(app_id: str, uid: str) -> bool`

### `is_tester_db(uid: str) -> bool`

### `record_app_usage(uid: str, app_id: str, usage_type: UsageHistoryType, conversation_id: Optional[str] = None, message_id: Optional[str] = None, timestamp: Optional[datetime] = None) -> Dict[str, Any]`

### `delete_persona_db(persona_id: str) -> None`

### `get_personas_by_username_db(persona_id: str) -> Optional[List[Dict[str, Any]]]`

### `get_persona_by_username_db(username: str) -> Optional[Dict[str, Any]]`

### `get_persona_by_id_db(persona_id: str) -> Optional[Dict[str, Any]]`

### `get_persona_by_uid_db(uid: str) -> Optional[Dict[str, Any]]`

### `get_user_persona_by_uid(uid: str) -> Optional[Dict[str, Any]]`

### `get_persona_by_twitter_handle_db(handle: str) -> Optional[Dict[str, Any]]`

### `get_persona_by_username_twitter_handle_db(username: str, handle: str) -> Optional[Dict[str, Any]]`

### `get_omi_personas_by_uid_db(uid: str) -> List[Dict[str, Any]]`

### `get_omi_persona_apps_by_uid_db(uid: str) -> List[Dict[str, Any]]`

### `update_persona_in_db(persona_data: Dict[str, Any]) -> None`

### `migrate_app_owner_id_db(new_id: str, old_id: str) -> None`

### `create_api_key_db(app_id: str, api_key_data: Dict[str, Any]) -> Dict[str, Any]`

Create a new API key for an app in the database

### `get_api_key_by_hash_db(app_id: str, hashed_key: str) -> Optional[Dict[str, Any]]`

Get an API key by its hash value

### `list_api_keys_db(app_id: str) -> List[Dict[str, Any]]`

List all API keys for an app (excluding the hashed values)

### `delete_api_key_db(app_id: str, key_id: str) -> bool`

Delete an API key.

Returns False when no key was stored under [key_id], so callers can tell a
confirmed revocation from a delete that removed nothing.

## Internal functions

### `_typed_doc(doc: Any) -> Dict[str, Any]`
