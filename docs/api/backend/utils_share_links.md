# `utils.share_links`

<small>`utils/share_links.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/share_links.py)</small>

Public share-link base URL for self-hosting (#4339).

Default production host remains ``https://h.omi.me``. Override with
``OMI_SHARE_BASE_URL`` (scheme + host, optional path prefix, no trailing slash).

**`DEFAULT_SHARE_BASE_URL`** = `'https://h.omi.me'`

**`_ENV_KEY`** = `'OMI_SHARE_BASE_URL'`


## Functions

### `share_base_url() -> str`

Return the configured share origin (no trailing slash).

### `share_host() -> str`

Hostname used when minting share URLs (lowercase netloc without userinfo).

### `accepted_share_hosts() -> frozenset[str]`

Hosts accepted when parsing inbound share URLs.

Always includes the production default so existing ``h.omi.me`` links keep
resolving even when ``OMI_SHARE_BASE_URL`` is customized.

### `build_share_url(path: str) -> str`

Join ``share_base_url()`` with a path that starts with ``/``.
