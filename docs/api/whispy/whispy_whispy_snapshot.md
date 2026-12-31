# `whispy.whispy.snapshot`

<small>`whispy/whispy/snapshot.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/snapshot.py)</small>

One-call local sensing snapshot: physical + textual descriptors.

    import whispy
    snap = whispy.snapshot(seconds=3)
    print(snap["scene"])                 # "radar: high motion ... | ble scan: 11 emitters ..."
    snap["sensors"]["radar-a316"]        # {"type", "n", "fields", "text", "cues"}

Opens every (or the selected) local sensor for ``seconds``, cuts one
synchronized window, describes it, and closes the sensors again. No
cloud, no daemon required — the same descriptors a Thoth node uplinks.

## Functions

### `snapshot(seconds: float = 3.0, *, device: Any = None, sensors: Optional[Iterable[str]] = None, detail: str = 'descriptors', text: bool = True, describer: Any = None) -> Dict[str, Any]`

Capture ``seconds`` of local sensing and describe it.
