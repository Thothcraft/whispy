# `preferences.dart`

<small>`backend/preferences.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/preferences.dart)</small>

## class `SharedPreferencesUtil`

### `SharedPreferencesUtil()`

### `setAppearanceMode(String mode)`

### `_migrateAppearanceDefault()`

Pin Light for everyone who never chose an appearance by hand. The Oct 4 2026
upgrade (#20355) gave existing installs System, so phones in dark mode opened a
dark Omi without anyone asking for it; that migrated value is flipped to Light
once. The migration marker is only ever written here, so a stored System whose
marker still says System came from the migration, not from Settings. Explicit
Dark, and System chosen after a Light default, are kept.

### `_quarantineBootSettings()`

### `_loadCapturePolicy()`

Loads the canonical capture policy and performs the one-time migration
from the two legacy booleans.  A failed migration leaves the legacy keys
untouched and keeps Dart fail-closed until a later successful write.

### `_persistCapturePolicy(CapturePolicy policy)`

### `_removeLegacyCapturePolicy()`

### `_reconcileNativeCapturePolicy()`

Native capture can outlive the Flutter engine. If it has already seen a
newer policy revision, keep Dart closed until a newer explicit intent
catches it up. This is the recovery path for a failed write followed by
Flutter engine reconstruction in the same process.

### `_applyNativeCapturePolicy(CapturePolicy policy)`

### `_invokeCapturePolicyBridge(String method, Map<String, Object> arguments)`

### `setCaptureMuted(bool muted)`

Persists a new capture authorization in revision order.

Writes are serialized because native readers may observe the preference
outside Dart.  A failed write is surfaced to the caller and leaves the
effective in-memory state muted.  If a newer request arrives while an
older write is pending, the older completion cannot publish stale state.

### `migrateAuthTokenFromPrefs()`

One-time move of `authToken` from SharedPreferences into secure storage.

Called from [init] at startup. Idempotent: a prefs flag skips work after
the first successful pass. If secure storage already has a token, the
prefs copy is discarded so we never overwrite a newer secure value.

### `_readSecureAuthToken()`

### `_writeSecureAuthToken(String value)`

### `_deleteSecureAuthToken()`

### `_syncNativeAuthToken(String value)`

Native Android still reads SharedPreferences. Mirror the live token there
under a dedicated key so background streaming survives the secure migration.

### `reload()`

Picks up values written natively (the Dart cache doesn't see those otherwise).

### `btDevice(BtDevice value)`

### `btDeviceSet(BtDevice value)`

### `btDeviceAdd(BtDevice value)`

### `_upsertBtDevice(BtDevice value)`

### `saveCustomSttConfig(CustomSttConfig value)`

### `getConfigForProvider(SttProvider provider)`

### `saveConfigForProvider(SttProvider provider, CustomSttConfig config)`

### `readChatRepliesAloud(bool value)`

### `taskCategoryOrder(Map<String, List<String>> value)`

### `taskGoalLinks(Map<String, String> value)`

### `migrateAutoRemoveSyncedCopiesDefault()`

One-time split of the auto-remove default, decided on the FIRST launch
that runs this build. `onboardingCompleted == true` can only mean "an
existing install upgraded" on that first launch — on any later launch it
equally describes a fresh install that onboarded since, which must keep
the getter's ON default. So:
- already onboarded → existing user: pin OFF once (key first, marker
second, so a crash mid-migration re-runs instead of half-applying);
- not yet onboarded → mark the install immediately so later launches
never mistake it for an upgrade; the ON default governs it until the
user toggles.

### `appsList(List<App> value)`

### `enableApp(String value)`

### `disableApp(String value)`

### `cachedConversations(List<ServerConversation> value)`

### `recordConfirmedConversationDelete(String id)`

Fence stale writers and persist the confirmed deletion before cache eviction.

### `loadCachedConversations()`

Restore full history off the UI isolate. A cleared/replaced account never
receives an old completion; a racing cache write gets one fresh attempt.
The synchronous getter remains available to compatibility-only callers.

### `cacheConversations(List<ServerConversation> value)`

Same as the [cachedConversations] setter, but encodes a large list off the
UI isolate. The cache holds full transcripts and is refreshed on resume.

### `evictCachedConversation(String id)`

Removes a confirmed deletion from both the current cache and any legacy
conversation snapshot that could seed it again on reopen. Returns whether
both snapshots were evicted so the caller can retire its in-memory guard.

### `_persistConversationCacheEviction(String ownerUid, String id)`

### `_excludeConfirmedConversationDeletes(List<ServerConversation> rows)`

### `cachedMessages(List<ServerMessage> value)`

### `pendingMemories(List<Memory> value)`

### `addPendingMemory(Memory memory)`

### `_hasId(String encoded, String id)`

### `clearPendingMemories()`

### `getPersonById(String id)`

### `cachedPeople(List<Person> value)`

### `addCachedPerson(Person person)`

### `removeCachedPerson(String personId)`

### `replaceCachedPerson(Person person)`

### `speakerLabelLastUsedMs(Map<String, int> value)`

### `modifiedConversationDetails(ServerConversation? value)`

### `authToken(String value)`

### `clearUserDisplayCache()`

Clears persisted user identity and server-backed display caches while
preserving device, onboarding, permissions, and offline recording state.

### `scopeLegacyUserDataForCurrentUser()`

### `_scopeLegacyUserData(String ownerUid)`

### `_mergeJsonLists(String? existing, String legacy)`

### `lastAnnouncementCheckTime(DateTime? value)`

### `saveString(String key, String value)`

### `saveStringList(String key, List<String> value)`

### `remove(String key)`

### `clear()`
