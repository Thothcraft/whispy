# `server.data_validation`

<small>`server/data_validation.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/data_validation.py)</small>

Data Validation and Loading System.

This module provides strict data validation for uploaded files:
- Enforces recognized file types (CSI, GeneralCSV, Image, Video)
- Requires metadata files with correct required fields
- Type-specific loaders with statistics reporting
- Automatic metadata extraction and validation

Recognized File Types:
- CSI (csv): 128 numbers in CSI array + RSSI per line
- GeneralCSV (csv): Comma-separated features with optional header
- Image (png, jpeg, jpg, gif, bmp, webp, tiff)
- Video (mp4, avi, mov, mkv, webm)

**`FILE_TYPE_EXTENSIONS`** = `{FileType.CSI: ['.csv'], FileType.GENERAL_CSV: ['.csv'], FileType.IMAGE: ['.png', '.jpeg', '.jpg', '.gif', '.bmp', '.web`

**`MIME_TYPE_MAPPING`** = `{'text/csv': [FileType.CSI, FileType.GENERAL_CSV], 'application/json': [FileType.IMU], 'image/png': [FileType.IMAGE], 'i`


## class `FileType(str, Enum)`

Recognized file types for the platform.

- **`CSI`** = `'csi'`
- **`GENERAL_CSV`** = `'general_csv'`
- **`IMAGE`** = `'image'`
- **`VIDEO`** = `'video'`
- **`IMU`** = `'imu'`
- **`UNKNOWN`** = `'unknown'`

## class `MetadataSchema`

Base metadata schema with required fields.

Decorators: `dataclass`

- **`file_type`** = `str`
- **`label`** = `str`
- **`description`** = `Optional[str]`
- **`filename`** = `Optional[str]`
- **`file_size`** = `Optional[int]`
- **`uploaded_at`** = `Optional[str]`
- **`file_hash`** = `Optional[str]`
- **`is_valid`** = `bool`
- **`validation_errors`** = `List[str]`

## class `CSIMetadata(MetadataSchema)`

Metadata schema for CSI files.

Decorators: `dataclass`

- **`num_subcarriers`** = `int`
- **`sampling_rate_hz`** = `Optional[float]`
- **`antenna_config`** = `Optional[str]`
- **`bandwidth_mhz`** = `Optional[int]`
- **`num_lines`** = `Optional[int]`
- **`valid_lines`** = `Optional[int]`
- **`bad_lines`** = `Optional[int]`
- **`rssi_min`** = `Optional[float]`
- **`rssi_max`** = `Optional[float]`
- **`rssi_mean`** = `Optional[float]`
- **`duration_seconds`** = `Optional[float]`

## class `GeneralCSVMetadata(MetadataSchema)`

Metadata schema for general CSV files.

Decorators: `dataclass`

- **`has_header`** = `bool`
- **`delimiter`** = `str`
- **`num_columns`** = `Optional[int]`
- **`column_names`** = `Optional[List[str]]`
- **`num_rows`** = `Optional[int]`
- **`feature_types`** = `Optional[Dict[str, str]]`

## class `ImageMetadata(MetadataSchema)`

Metadata schema for image files.

Decorators: `dataclass`

- **`width`** = `Optional[int]`
- **`height`** = `Optional[int]`
- **`channels`** = `Optional[int]`
- **`format`** = `Optional[str]`
- **`color_mode`** = `Optional[str]`

## class `VideoMetadata(MetadataSchema)`

Metadata schema for video files.

Decorators: `dataclass`

- **`width`** = `Optional[int]`
- **`height`** = `Optional[int]`
- **`fps`** = `Optional[float]`
- **`duration_seconds`** = `Optional[float]`
- **`num_frames`** = `Optional[int]`
- **`codec`** = `Optional[str]`

## class `IMUMetadata(MetadataSchema)`

Metadata schema for IMU data files.

Decorators: `dataclass`

- **`sampling_rate_hz`** = `Optional[float]`
- **`axes`** = `List[str]`
- **`num_samples`** = `Optional[int]`
- **`duration_seconds`** = `Optional[float]`

## class `ValidationResult`

Result of file validation.

Decorators: `dataclass`

- **`is_valid`** = `bool`
- **`file_type`** = `FileType`
- **`metadata`** = `Optional[MetadataSchema]`
- **`errors`** = `List[str]`
- **`warnings`** = `List[str]`
- **`statistics`** = `Dict[str, Any]`

### `to_dict(self) -> Dict[str, Any]`

## class `BaseDataLoader`

Base class for type-specific data loaders.

- **`file_type`** = `FileType`

### `__init__(self)`

### `validate(self, content: bytes, filename: str, metadata: Optional[Dict] = None) -> ValidationResult`

Validate file content and metadata.

### `load(self, content: bytes, config: Optional[Dict] = None) -> Tuple[Any, Dict[str, Any]]`

Load and parse file content. Returns (data, statistics).

### `extract_metadata(self, content: bytes, filename: str) -> Dict[str, Any]`

Extract metadata from file content.

## class `CSIDataLoader(BaseDataLoader)`

Loader for CSI (Channel State Information) data files.

Expected format: CSV with rows containing CSI arrays
Each row: type,seq,mac,rssi,rate,noise_floor,fft_gain,agc_gain,channel,local_timestamp,sig_len,rx_state,len,first_word,[csi_data]
CSI data: 128 complex numbers as [imag1,real1,imag2,real2,...]

- **`file_type`** = `FileType.CSI`
- **`EXPECTED_SUBCARRIERS`** = `64`

### `validate(self, content: bytes, filename: str, metadata: Optional[Dict] = None) -> ValidationResult`

Validate CSI file format and metadata.

### `load(self, content: bytes, config: Optional[Dict] = None) -> Tuple[np.ndarray, Dict[str, Any]]`

Server-side CSI window parsing was removed with the training stack.

Windowing/parsing now lives in the Whispy edge SDK. Structural
validation via ``validate()`` remains available.

### `extract_metadata(self, content: bytes, filename: str) -> Dict[str, Any]`

Extract metadata from CSI file.

## class `GeneralCSVDataLoader(BaseDataLoader)`

Loader for general CSV files with comma-separated features.

- **`file_type`** = `FileType.GENERAL_CSV`

### `validate(self, content: bytes, filename: str, metadata: Optional[Dict] = None) -> ValidationResult`

Validate general CSV file format.

### `load(self, content: bytes, config: Optional[Dict] = None) -> Tuple[np.ndarray, Dict[str, Any]]`

Load CSV data as numpy array.

### `extract_metadata(self, content: bytes, filename: str) -> Dict[str, Any]`

**Internal methods**

### `_detect_column_type(self, values: List[str]) -> str`

Detect the type of a column based on sample values.

## class `ImageDataLoader(BaseDataLoader)`

Loader for image files.

- **`file_type`** = `FileType.IMAGE`
- **`SUPPORTED_EXTENSIONS`** = `['.png', '.jpeg', '.jpg', '.gif', '.bmp', '.webp', '.tiff']`

### `validate(self, content: bytes, filename: str, metadata: Optional[Dict] = None) -> ValidationResult`

Validate image file.

### `load(self, content: bytes, config: Optional[Dict] = None) -> Tuple[np.ndarray, Dict[str, Any]]`

Load image as numpy array.

### `extract_metadata(self, content: bytes, filename: str) -> Dict[str, Any]`

## class `VideoDataLoader(BaseDataLoader)`

Loader for video files.

- **`file_type`** = `FileType.VIDEO`
- **`SUPPORTED_EXTENSIONS`** = `['.mp4', '.avi', '.mov', '.mkv', '.webm', '.m4v']`

### `validate(self, content: bytes, filename: str, metadata: Optional[Dict] = None) -> ValidationResult`

Validate video file.

### `load(self, content: bytes, config: Optional[Dict] = None) -> Tuple[np.ndarray, Dict[str, Any]]`

Load video frames as numpy array.

### `extract_metadata(self, content: bytes, filename: str) -> Dict[str, Any]`

## class `IMUDataLoader(BaseDataLoader)`

Loader for IMU (Inertial Measurement Unit) data files.

- **`file_type`** = `FileType.IMU`

### `validate(self, content: bytes, filename: str, metadata: Optional[Dict] = None) -> ValidationResult`

Validate IMU data file.

### `load(self, content: bytes, config: Optional[Dict] = None) -> Tuple[np.ndarray, Dict[str, Any]]`

Server-side IMU window parsing was removed with the training stack.

Windowing/parsing now lives in the Whispy edge SDK. Structural
validation via ``validate()`` remains available.

### `extract_metadata(self, content: bytes, filename: str) -> Dict[str, Any]`

## class `DataLoaderRegistry`

Registry for type-specific data loaders.

- **`_loaders`** = `Dict[FileType, BaseDataLoader]`

### `register(cls, file_type: FileType, loader: BaseDataLoader)`

`@classmethod`

Register a loader for a file type.

### `get_loader(cls, file_type: FileType) -> Optional[BaseDataLoader]`

`@classmethod`

Get loader for a file type.

### `detect_file_type(cls, content: bytes, filename: str) -> FileType`

`@classmethod`

Detect file type from content and filename.

Uses content-based detection (extension + first-line analysis) instead of
filename conventions. CSI files are identified by their specific header:
type,seq,mac,rssi,rate,noise_floor,fft_gain,agc_gain,channel,local_timestamp,sig_len,rx_state,len,first_word,data

### `validate_file(cls, content: bytes, filename: str, metadata: Optional[Dict] = None) -> ValidationResult`

`@classmethod`

Validate a file using the appropriate loader.

### `load_file(cls, content: bytes, filename: str, config: Optional[Dict] = None) -> Tuple[Any, Dict[str, Any]]`

`@classmethod`

Load a file using the appropriate loader.

## Functions

### `validate_metadata_file(metadata_content: bytes, data_file_type: FileType) -> Tuple[bool, Dict[str, Any], List[str]]`

Validate a metadata JSON file for a data file.

Required fields for all types:
- file_type: Must match the data file type
- label: Classification label for the data

Optional fields:
- description: Human-readable description
- Additional type-specific fields

Returns:
    Tuple of (is_valid, parsed_metadata, errors)

### `create_metadata_template(file_type: FileType) -> Dict[str, Any]`

Create a metadata template for a file type.
