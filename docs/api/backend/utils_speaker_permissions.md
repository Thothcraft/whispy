# `utils.speaker_permissions`

<small>`utils/speaker_permissions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_permissions.py)</small>

Plan entitlements for speaker labeling, kept light for routes and services.

## Functions

### `named_speaker_prompts_allowed(uid: str) -> bool`

Naming other people follows the named speaker-ID entitlement (paid plans).

"Is this you?" never calls this: the owner check is free for everyone.
