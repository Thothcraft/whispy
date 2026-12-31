# `database.csat`

<small>`database/csat.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/csat.py)</small>

Server-driven config + storage for the in-app product CSAT ask.

Firestore layout:

  Collection: csat_config — Document ID: product (singleton)

    enabled: bool             default true when the doc is missing
    title: str                default "How would you rate Omi Desktop?"
    body: str                 optional subtitle, default ""
    thank_you_text: str       default "Thank you!"
    refer_cta_text: str       default "Enjoying Omi? Give a friend a free month."
    question_threshold: int   1..50, default 3
    comment_max_score: int    1..5, default 3
    revision: int             incremented on every admin save
    updated_at: number        unix seconds
    updated_by: str           admin uid

  Collection: csat_ratings — Document ID: "{platform}_{uid}"

    uid, platform, app_version, score, comment, revision, created_at

Ratings are create-only (Firestore `create` is an atomic exists=false
compare-and-create): a user gets exactly one rating per platform and a
resubmit never overwrites the first answer.

The config singleton is admin-authored on admin.omi.me; the backend GET is
the only client read path. The doc is cached 60s like app_review_config so
admin copy edits reach clients within one poll (~5 min) plus the cache.

**`CONFIG_COLLECTION`** = `'csat_config'`

**`CONFIG_DOC`** = `'product'`

**`RATINGS_COLLECTION`** = `'csat_ratings'`

**`PLATFORMS`** = `{'macos', 'windows', 'ios', 'android'}`

**`_CACHE_KEY`** = `'csat_config:product'`

**`_CACHE_TTL_SECONDS`** = `60`

**`MAX_APP_VERSION_LENGTH`** = `32`

**`MAX_COMMENT_LENGTH`** = `500`

**`DEFAULT_TITLE`** = `'How would you rate Omi Desktop?'`

**`DEFAULT_THANK_YOU_TEXT`** = `'Thank you!'`

**`DEFAULT_REFER_CTA_TEXT`** = `'Enjoying Omi? Give a friend a free month.'`


## Functions

### `normalize_config(raw: Dict[str, Any] | None) -> Dict[str, Any]`

Coerce a stored (possibly admin-mangled) config doc to the client shape.

Pure so both the backend GET and tests can pin the contract: unknown or
out-of-range fields fall back to defaults / clamps, never 500.

### `get_product_config() -> Dict[str, Any]`

Return the product CSAT config, normalized, cached for 60s.

### `submit_rating(*, uid: str, platform: str, app_version: str, score: int, comment: str, revision: int) -> Tuple[str, bool]`

Create the user's one rating doc for the platform.

The comment is dropped server-side when the score is above the current
`comment_max_score` (the client may still send one — the server wins).
Returns `(doc_id, created)`; `created=False` means a rating already
existed and was left untouched.

## Internal functions

### `_clamped_int(raw: Any, default: int, low: int, high: int) -> int`

### `_fetch_config() -> Dict[str, Any]`
