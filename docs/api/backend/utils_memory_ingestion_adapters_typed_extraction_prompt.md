# `utils.memory_ingestion.adapters.typed_extraction_prompt`

<small>`utils/memory_ingestion/adapters/typed_extraction_prompt.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory_ingestion/adapters/typed_extraction_prompt.py)</small>

Typed memory extraction prompt for benchmark / layered-pipeline runs.

The production prompt asks for free-text memories only, so every frame arrives
keyless (generic ``related_to`` with no structured arguments) and the layer-2
typed consolidation resolver has nothing to merge on. This prompt asks the
same single call to also emit a typed proposition: a predicate from a fixed
vocabulary plus named argument slots. It does not add model calls.

v2 (2026-06-12): Simplified from v1's ~245-line prompt to ~160 lines.
Removed redundant exclusion sections (anti-hallucination + strict exclusions +
double-check were 77+11 lines repeating the same rules). Consolidated three
contradictory conservative-bias phrases into one clear principle. Resolved
date/time vs plan predicate contradiction. Removed quality-over-quantity section
that fought against lean-toward-extraction guidance.

v3 (2026-06-13): Diagnostic-driven overhaul. Root causes of H=75%/F1=0.162:
  (1) No negative few-shots → model never learns [] output → added Examples 6-8.
  (2) Liberal default ("extract when in doubt") → flipped to conservative default.
  (3) Source-blind prompt → added SOURCE TYPE DETECTION section.
  (4) is_currently_true catch-all too broad → tightened to <10% of extractions.
  (5) No noise definition → added NOISE SIGNALS section.
  (6) "Do NOT skip" note contradicted exclusion rules → softened.
  (7) Dead predicates removed (decided_to_use, belongs_to_project → merged).

**`TYPED_PREDICATES`** = `['plans_travel_to', 'prefers', 'dislikes', 'works_on', 'considering_using', 'committed_to_do', 'knows_person', 'has_birt`


## Functions

### `render_source_guidance(source_type: str) -> str`

Render source-aware extraction guidance from a declared source_type.

This REPLACES the v3 'SOURCE TYPE DETECTION' heuristic section.
Instead of guessing from text patterns, we receive the definitive source type
and emit precise behavioral instructions.

Backward compatible: if source_type is unknown/empty, returns neutral guidance
that tells the model to use standard rules (no suppression).
