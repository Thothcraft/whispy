# `whispy-sensor-opencv-camera.whispy_sensor_opencv_camera`

<small>`whispy-sensor-opencv-camera/whispy_sensor_opencv_camera/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-sensor-opencv-camera/whispy_sensor_opencv_camera/__init__.py)</small>

OpenCV camera sensor adapter — physical camera discovery for Whispy.

Enumerates real capture devices via ``cv2.VideoCapture`` and exports each
as a :class:`SensorDescriptor` with a stable id derived from the device's
persistent hardware identity where the OS exposes one (Windows PnP
instance id via WMI; otherwise a backend+index fallback).

The adapter knows nothing about what consumes the frames — person
detectors, recorders, and remote streamers all receive the same
normalized ``SensorSample``::

    payload = {"encoding": "jpeg", "width": 1280, "height": 720,
               "data": "<base64 jpeg>"}

## class `_CameraHandle(SensorHandle)` *(internal)*

Streams normalized JPEG frames from one camera descriptor.

### `__init__(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None)`

### `info(self)`

`@property`

### `descriptor(self) -> SensorDescriptor`

`@property`

### `stream(self, max_samples: Optional[int] = None) -> Iterator[SensorSample]`

### `latest(self) -> Optional[SensorSample]`

### `close(self) -> None`

**Internal methods**

### `_open(self)`

### `_stream_burst(self, burst_s: Optional[float] = None) -> Iterator[SensorSample]`

One open→read→close cycle — ``burst_s`` seconds of streaming
(or forever when None). The device is always released on exit.

## class `OpenCvCameraAdapter(SensorAdapter)`

Discovers UVC/integrated cameras via OpenCV.

``discover()`` probes capture indices ``0..max_index`` and pairs them
with OS-reported camera names/ids when available (Windows PnP). Each
camera gets a stable id ``camera-<sha1(hardware_id)[:4]>``.

### `__init__(self, max_index: int = 4)`

### `metadata(self) -> SensorMeta`

### `discover(self) -> List[SensorDescriptor]`

### `connect(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None) -> _CameraHandle`

### `health(self) -> HealthReport`

### `close(self) -> None`

## Internal functions

### `_windows_camera_devices() -> List[Dict[str, str]]`

PnP camera instances on Windows: name + persistent InstanceId.

### `_backend_flag() -> int`
