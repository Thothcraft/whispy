# `whispy.whispy.datasets`

<small>`whispy/whispy/datasets/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/datasets/__init__.py)</small>

Local dataset helpers — recorded captures as training data.

## class `Dataset`

A local collection of labeled SensorSample sequences.

Stored as a directory of ``*.jsonl`` files — one sample per line —
plus an optional ``labels.json`` mapping.

### `__init__(self, path: str)`

### `add(self, sample: SensorSample, split: str = 'train') -> None`

### `samples(self, split: str = 'train') -> Iterator[SensorSample]`

### `__len__(self) -> int`
