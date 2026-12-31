# `utils.llm.notes_packet`

<small>`utils/llm/notes_packet.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_packet.py)</small>

The per-conversation input packet shared by agent, one-shot, rich and fallback notes.

Building a shadow packet performs no LLM calls. Input text stays in memory; only
byte counts and structural differences may enter comparison receipts.

**`PACKET_VERSION`** = `2`

**`FLAG`** = `'NOTES_PACKET_V2_MODE'`

**`NOTES_SERVE_PERCENT_ENV`** = `'NOTES_PACKET_V2_MODE_SERVE_PERCENT'`

**`NOTES_SERVE_DIGESTS_ENV`** = `'NOTES_PACKET_V2_MODE_SERVE_UID_SHA256S'`

**`PACKET_RULES`** = `"Use the packet's output_language for the title, overview, sections, tasks, participants and events,\nregardless of the `


## Functions

### `notes_people(uid: str | None, inputs: Mapping[str, Any]) -> list[dict[str, Any]]`

Load People spellings only for the packet serving cohort.

### `get_evidence(uid: str | None, conversation_id: str | None) -> SpeakerEvidence | None`

L2 is additive and may not be installed/serving yet; absence preserves labels.

### `build_notes_packet(*, prefix: Any, uid: str | None, capture_evidence: str, words: int, inputs: Mapping[str, Any], supplemental: Mapping[str, Any] | None = None, evidence: SpeakerEvidence | None = None) -> dict[str, Any]`

One builder. Supplemental agent lookups enrich the same contract, never replace it.

### `select_notes_packet(legacy: Mapping[str, Any], *, prefix: Any, uid: str | None, capture_evidence: str, words: int, inputs: Mapping[str, Any]) -> dict[str, Any]`

Off does no work. Shadow builds/diffs only, then returns the identical old packet.

## Internal functions

### `_local_started_at_iso(started_at: datetime, tz: str | None) -> str`

Restore #4773's deterministic local wall-clock conversion (naive capture = UTC).

### `_select_packet(legacy: Mapping[str, Any], *, prefix: Any, uid: str | None, capture_evidence: str, words: int, inputs: Mapping[str, Any]) -> dict[str, Any]`
