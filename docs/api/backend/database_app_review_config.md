# `database.app_review_config`

<small>`database/app_review_config.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/app_review_config.py)</small>

Server-driven config for toggling subscription-surface visibility per
platform and app version.

Stored in Firestore so the flag can be flipped without a redeploy:

  Collection: app_review_config
  Document ID: ios | android | macos
  Fields:
    hidden_versions: list[str]   # e.g. ["1.0.531", "1.0.531+607"]
    reviewer_uids:   list[str]   # specific UIDs to always hide for

A version in `hidden_versions` matches the app version using the same
semantic-vs-build comparison the announcements module already uses, so an
entry like "1.0.531" matches every build of that semantic version.

**`_CACHE_KEY_PREFIX`** = `'app_review_config:'`

**`_CACHE_TTL_SECONDS`** = `60`

**`_SUPPORTED_PLATFORMS`** = `{'ios', 'android', 'macos'}`


## Functions

### `get_review_config(platform: object) -> dict[str, Any]`

Return the review-config doc for a platform, cached for 60s.

### `should_hide_subscription_ui(uid: object, platform: object, app_version: object) -> bool`

True when subscription surfaces should be hidden for this caller.

## Internal functions

### `_fetch_review_config(platform: object) -> dict[str, Any]`
