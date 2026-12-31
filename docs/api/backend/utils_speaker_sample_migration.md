# `utils.speaker_sample_migration`

<small>`utils/speaker_sample_migration.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_sample_migration.py)</small>

Speaker sample migration utility.

Provides functions for migrating speaker samples across versions:
- v1 → v2: Add transcripts to samples
- v2 → v3: Regenerate embeddings using /v2/embedding API
- v1 → v3: Full migration (transcripts + new embeddings)

Uses in-process locking to prevent concurrent migrations.

## Functions

### `async migrate_person_samples_v1_to_v2(uid: str, person: Dict[str, Any]) -> Dict[str, Any]`

Migrate person's speech samples from v1 to v2.

v1: Only speech_samples (paths), no transcripts
v2: speech_samples + speech_sample_transcripts (parallel arrays)

Samples that fail quality checks are DROPPED along with speaker_embedding.

Uses in-process lock to prevent concurrent migration for same person.

Args:
    uid: User ID
    person: Person dict with 'id', 'speech_samples', 'speech_samples_version', etc.

Returns:
    Updated person dict with migrated fields

### `async migrate_person_samples_v2_to_v3(uid: str, person: Dict[str, Any]) -> Dict[str, Any]`

Migrate person's speech samples from v2 to v3.

v2: speech_samples + transcripts with v1 embeddings
v3: speech_samples + transcripts with v2 embeddings (regenerated)

Uses in-process lock to prevent concurrent migration for same person.

Args:
    uid: User ID
    person: Person dict with 'id', 'speech_samples', 'speech_samples_version', etc.

Returns:
    Updated person dict with migrated fields

### `async migrate_person_samples_v1_to_v3(uid: str, person: Dict[str, Any]) -> Dict[str, Any]`

Migrate person's speech samples from v1 to v3.

This is a composite migration: v1 → v2 → v3.

v1: Only speech_samples (paths), no transcripts, v1 embeddings
v3: speech_samples + transcripts with v2 embeddings

Args:
    uid: User ID
    person: Person dict with 'id', 'speech_samples', 'speech_samples_version', etc.

Returns:
    Updated person dict with migrated fields

### `async maybe_migrate_person_samples(uid: str, person: Dict[str, Any]) -> Dict[str, Any]`

Migrate person's speech samples to v3 if needed.

Checks speech_samples_version and triggers appropriate migration:
- v1 → v3 (composite through v2)
- v2 → v3

Args:
    uid: User ID
    person: Person dict

Returns:
    Updated person dict (may be unchanged if already v3 or migration fails)

## Internal functions

### `async _get_migration_lock(uid: str, person_id: str) -> asyncio.Lock`

Get or create a lock for the given uid/person_id pair.

Registers the caller as a holder so the entry is only evicted once every
caller that observed this lock object has finished. Callers must pair this
with _release_migration_lock in a finally block.

### `async _release_migration_lock(uid: str, person_id: str, lock: asyncio.Lock) -> None`
