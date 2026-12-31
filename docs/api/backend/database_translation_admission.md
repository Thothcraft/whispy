# `database.translation_admission`

<small>`database/translation_admission.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/translation_admission.py)</small>

Fail-closed Redis admission shared by live and explicit detail translation.

**`_RESERVE`** = `"\nif redis.call('EXISTS', KEYS[1]) == 1 or redis.call('EXISTS', KEYS[2]) == 1 then return 0 end\nlocal uid = tonumber(r`

**`_RELEASE`** = `"\nif redis.call('GET', KEYS[1]) ~= ARGV[1] or redis.call('GET', KEYS[2]) ~= ARGV[1] then return 0 end\nredis.call('DEL'`


## class `TranslationReservation`

Decorators: `dataclass(frozen=True)`

- **`keys`** = `tuple[str, str, str, str]`
- **`token`** = `str`
- **`reserved_chars`** = `int`

## Functions

### `reserve_translation(uid: str, conversation_id: str, target: str, source_revision: str, policy_version: str, reserved_chars: int, uid_daily_limit: int, global_daily_limit: int, *, client: Any = None, day: str | None = None, provider_deadline_seconds: float = 3.0) -> tuple[TranslationReservation | None, str]`

### `release_translation(reservation: TranslationReservation, actual_chars: int, *, client: Any = None) -> bool`

### `reservation_is_current(reservation: TranslationReservation, *, client: Any = None) -> bool`
