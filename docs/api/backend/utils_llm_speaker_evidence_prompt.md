# `utils.llm.speaker_evidence_prompt`

<small>`utils/llm/speaker_evidence_prompt.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/speaker_evidence_prompt.py)</small>

Render the identity policy's bands and probabilities, without re-thresholding them.

**`SPEAKER_RULES`** = `'SPEAKER ATTRIBUTION\n- Speaker keys identify voice clusters, never people by themselves.\n- Use names only for a label_`


## Functions

### `candidate_name(candidate: Any, people: list[dict[str, Any]]) -> str | None`

### `render_speaker_evidence(evidence: SpeakerEvidence | None, people: list[dict[str, Any]]) -> str`

List every candidate, best first, and every policy-selected notable similarity.
