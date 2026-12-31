# `utils.conversations.v3.sync_custody`

<small>`utils/conversations/v3/sync_custody.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/sync_custody.py)</small>

Conservative transfer of transcript-only V3 claims across sync redirects.

**`MAX_DONORS`** = `8`

**`MAX_CLAIMS`** = `64`

**`MAX_CARD_SOURCES`** = `16`

**`MAX_SEGMENTS`** = `4096`


## class `CustodyBlocked(ValueError)`

A bounded reason for keeping the original source and card in place.

## Functions

### `transfer(survivor, donors, load_card)`

Plan claim and card-link patches. All inputs come from the same transaction.

A claim is an absolute interval. Moving it needs evidence that every line
it could reserve on the survivor belongs to its existing card. A redirect
alone cannot prove equivalent playback or equivalent speech.

## Internal functions

### `_speech(row)`

### `_overlaps(left, right, start, end)`
