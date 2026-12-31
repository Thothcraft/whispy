# `utils.conversations.processing_speakers`

<small>`utils/conversations/processing_speakers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/processing_speakers.py)</small>

Bind enrichment retry custody at the conversation-processing boundary.

Speaker reconstruction is also imported by the smaller batch worker image;
keep the full enrichment scheduler dependency out of that shared layer.

## Functions

### `resolve_speakers_for_processing(uid, conversation, *, on_persist)`
