# `account_cutover_gate.dart`

<small>`services/account_cutover/account_cutover_gate.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/account_cutover/account_cutover_gate.dart)</small>

## enum `AccountCutoverGateDecision`

## class `AccountCutoverGate`

### `decide(AccountCutoverControl control)`

### `shouldUploadOfflineQueues(AccountCutoverControl control)`

Offline WAL / sync queues: drain only while product traffic is still
allowed (pre-migration fence). Quarantine always blocks uploads.

### `shouldQuarantineOfflineQueues(AccountCutoverControl control)`
