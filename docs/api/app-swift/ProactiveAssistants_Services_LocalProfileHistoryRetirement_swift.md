# `LocalProfileHistoryRetirement.swift`

<small>`ProactiveAssistants/Services/LocalProfileHistoryRetirement.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Services/LocalProfileHistoryRetirement.swift)</small>

## enum `LocalProfileHistoryRetirement`

Retirement of the local profile history table that released builds wrote.

Released builds committed every generation and edit to `ai_user_profiles` first and mirrored
it to the backend with a fire-and-forget PATCH whose failure was only logged, so the newest
row can be the only copy of a profile or a user correction. The table is therefore not
dropped by a migration: after the first successful backend read for an owner, the profile
service uploads that row when the backend lacks it, and drops the table only once nothing in
it is newer than the backend. A failed upload keeps the table for the next launch.

The Rewind database is per owner, so every step is bound to the owner whose read started it
(INV-AUTH-1): rows are read, uploaded and dropped only while that owner, with that session,
is still the one signed in.

## enum `Failure : Error, Equatable`

A failed read or an owner change; the table stays for the next attempt.

## enum `Contents : Equatable, Sendable`

What the owner's database holds.

## struct `Row : Equatable, Sendable`

The newest row of the retired table.

### `needsUpload(over cloud: CloudState?)`

Whether this row holds text the backend does not have.

- An unsynced row newer than the backend's profile (or with no backend profile) is a
generation or correction whose mirror PATCH failed.
- A row of the same generation as a profile the released mirror wrote (`source` nil or
`client`) but with different text is an edit whose mirror PATCH failed: released builds
edited the row in place and never cleared `backendSynced`.

## struct `CloudState : Equatable, Sendable`

The backend's profile, as far as the salvage decision needs it.

## struct `Owner : Sendable`

The owner a salvage is bound to.

## enum `Outcome : Equatable, Sendable`

How one salvage attempt ended.

## struct `Store : Sendable`

Database and network seam for the salvage; tests inject a fake.

## extension `LocalProfileHistoryRetirement .CloudState`
