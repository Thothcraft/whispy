# `utils.stt.brand_terms`

<small>`utils/stt/brand_terms.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/brand_terms.py)</small>

Normalize evidenced Omi variants (1590 Omi, 293 OMI, 235 omi, 142 Omie, 15 omie, 8 Omies/omies, 1 OMIs, 3 spelled letters); ambiguous forms need provider-side biasing, not text rewriting.

**`_SPELLED_LETTERS`** = `re.compile('o\\.?\\s+m\\.?\\s+i', re.IGNORECASE)`

**`_BRAND_TERM`** = `re.compile("(?<![\\w./@#?&=+-])(?:o\\.?\\s+m\\.?\\s+i|omies|omie(?:['’]s)?|omis|omi(?:['’]s)?)(?![\\w/@_]|[.?&=+-](?=\\w`


## Functions

### `normalize_brand_terms(text: str) -> str`

Standardize standalone Omi brand mentions while preserving surrounding text.

### `normalize_brand_segments(segments: list[dict[str, Any]]) -> list[dict[str, Any]]`

Normalize segment text in place and return the original list.
