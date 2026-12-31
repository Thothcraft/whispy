# `utils.github_releases`

<small>`utils/github_releases.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/github_releases.py)</small>

**`MAX_PAGES`** = `20`


## Functions

### `async get_omi_github_releases(cache_key: str, tag_filter: Optional[re.Pattern[str]] = None) -> Optional[List[Dict[str, Any]]]`

Fetch releases from GitHub API with caching.

When tag_filter is provided, paginates through all pages and returns only
releases whose tag_name matches the filter. Without tag_filter, returns
the first page of releases unfiltered.

Resilience: if GitHub returns errors or an empty list during an upstream
outage, we fall back to a longer-lived "last known good" cache so the
macos.omi.me download endpoint keeps serving the previous DMG link.

### `extract_key_value_pairs(markdown_content: str) -> Dict[str, Any]`
