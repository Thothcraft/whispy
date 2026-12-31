# `AIUserProfileService.swift`

<small>`ProactiveAssistants/Services/AIUserProfileService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Services/AIUserProfileService.swift)</small>

## struct `AIUserProfile : Equatable, Sendable`

The user's AI profile as the backend stores it (`users/{uid}.ai_user_profile`).

## enum `AIUserProfileRefreshError : LocalizedError, Equatable`

Why a manual refresh produced no profile. Each case is the message Settings shows.

## struct `AIUserProfileClient : Sendable`

Network seam over the backend profile routes; tests inject a fake.

## actor `AIUserProfileService`

Reader for the backend-owned AI user profile.

The backend selects the sources, synthesizes the profile and owns its daily cadence.
This actor keeps the last fetched profile in memory so the prompt builders that read
it on every turn stay cheap, refreshes that cache when it ages out, and routes the
Settings and file-exploration mutations to the backend.

### `invalidateCache()`

Forget the cached profile (user switch / sign-out). The next read fetches the new owner's.

### `getLatestProfile()`

The profile for prompt consumers. Served from memory; only the first read for an
owner waits on the network, and a stale cache is revalidated in the background.

### `fetchProfile()`

### `waitForLocalHistorySalvage()`

Wait for the local history salvage started by the last good read (tests).

### `refresh()`

Regenerate on the backend now. Throws `AIUserProfileRefreshError`.

### `updateProfileText(_ text: String, source: AIUserProfileEditSource = .userEdit)`

Replace the profile text. A user edit is kept by the next synthesis as a correction.

### `deleteProfile()`

Delete the profile. The backend generates a new one on its next trigger.

### `appendExploration(_ text: String)`

Fold a file-exploration answer into the profile (or start one with it).

A read-modify-write, so it needs a read the backend answered right before the write:
a failed read is not "no profile yet", and writing then would replace the profile with
the exploration text alone. Returns false without writing when that read fails.
