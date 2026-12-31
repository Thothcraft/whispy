# `models.speaker_label_provenance`

<small>`models/speaker_label_provenance.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/speaker_label_provenance.py)</small>

Single projection of where a segment's speaker identity came from.

**`_PUBLIC_SOURCES`** = `{'manual', 'auto', 'carried'}`


## Functions

### `project_source(segment: Mapping, decision: Optional[Mapping] = None) -> Optional[Source]`

manual | auto | carried for a labeled segment, else None.

A winning receipt decision outranks every stored field: its ``source``
marks carried-over identities, everything else it wrote is manual.
Without a receipt the persisted public value is honored, then the
internal match evidence proves an automatic label. An identity with no
provenance at all projects None rather than guessing.
