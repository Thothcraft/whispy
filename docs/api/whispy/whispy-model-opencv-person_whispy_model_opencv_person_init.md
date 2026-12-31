# `whispy-model-opencv-person.whispy_model_opencv_person`

<small>`whispy-model-opencv-person/whispy_model_opencv_person/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-model-opencv-person/whispy_model_opencv_person/__init__.py)</small>

opencv-haar-person — installable person-presence model for Whispy.

A ``Processor`` plugin that consumes camera frames (JPEG/RGB payloads)
from a :class:`SensorWindow` and emits ``person``/``no_person``
predictions with detection boxes in ``attributes``.

The model knows nothing about which camera produced the frame — a
Windows webcam, a Pi camera, or a recorded fixture all arrive as the
same normalized ``SensorSample`` payloads.

Manifest equivalent::

    name: opencv-haar-person
    inputs:
      - name: video
        modality: camera
        capabilities: [rgb8_or_jpeg]
    outputs:
      task: person_presence
      labels: [person, no_person]
    resources: {cpu: true, gpu: false, memory_mb: 200}

**`DEFAULT_CASCADES`** = `('haarcascade_frontalface_default.xml', 'haarcascade_upperbody.xml')`


## class `HaarPersonModel(Processor)`

Haar-cascade person detector over camera frames.

Config::

    {
        "cascades": ["haarcascade_frontalface_default.xml"],
        "scale_factor": 1.1,
        "min_neighbors": 5,
        "min_size": [48, 48],
        "input": "video"          # bound input name
    }

### `__init__(self, config: Optional[Dict[str, Any]] = None)`

### `metadata(self) -> ProcessorMeta`

### `health(self) -> Dict[str, Any]`

### `predict(self, window: SensorWindow) -> Prediction`

**Internal methods**

### `_load_cascades(self) -> List[Any]`

### `_decode_frame(sample) -> Optional[Any]`

`@staticmethod`

SensorSample payload → BGR ndarray (jpeg/png/rgb8/gray).

### `_dedupe(boxes: List[List[int]], iou: float = 0.4) -> List[List[int]]`

`@staticmethod`

Drop boxes largely contained in another box.
