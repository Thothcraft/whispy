# `utils.user_language`

<small>`utils/user_language.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/user_language.py)</small>

Normalization for the user's stored primary-language preference.

``PATCH /v1/users/language`` accepted any string, so clients that sent a language
*name* persisted values like ``"japanese"``. No STT capability map can match a name,
and every consumer reads this field expecting an ISO code.

## Functions

### `normalize_user_language(raw: Optional[str]) -> Optional[str]`

Return a storable language preference, or None when it cannot be resolved.

Region qualifiers survive (``pt-BR`` stays ``pt-BR``) because only the base code
drives provider capability. A recognized language name resolves to its base code
so older clients keep working instead of persisting an unusable value.

## Internal functions

### `_is_region_subtag(subtag: str) -> bool`

Accept one region/script qualifier (``US``, ``419``, ``Hans``), never a tail of junk.
