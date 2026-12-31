# `server.file_type_detector`

<small>`server/file_type_detector.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/file_type_detector.py)</small>

File Type Detection Module.

This module provides content-based file type detection using:
1. File extension
2. First-line/header analysis
3. Content pattern matching

Supports detection of:
- CSI (WiFi Channel State Information) CSV files
- General CSV files with time-dependent features
- IMU (JSON/JSONL) files
- Image files
- Video files

CSI files are identified by their specific header:
type,seq,mac,rssi,rate,noise_floor,fft_gain,agc_gain,channel,local_timestamp,sig_len,rx_state,len,first_word,data

The 'data' column contains 128 numbers representing CSI values.

**`CSI_HEADER_COLUMNS`** = `['type', 'seq', 'mac', 'rssi', 'rate', 'noise_floor', 'fft_gain', 'agc_gain', 'channel', 'local_timestamp', 'sig_len', '`

**`CSI_HEADER_START`** = `'type,seq,mac,rssi,rate,noise_floor,fft_gain,agc_gain,channel,local_timestamp,sig_len,rx_state,len,first_word,data'`

**`CSI_DATA_ARRAY_LENGTH`** = `128`

**`MINUTE_DIR_RE`** = `re.compile('^\\d{8}_\\d{4}$')`

**`EXTENSION_TO_TYPE`** = `{'.csv': [DetectedFileType.CSI, DetectedFileType.GENERAL_CSV], '.json': [DetectedFileType.IMU], '.jsonl': [DetectedFileT`


## class `DetectedFileType(str, Enum)`

Detected file types.

- **`CSI`** = `'csi'`
- **`GENERAL_CSV`** = `'general_csv'`
- **`IMU`** = `'imu'`
- **`IMAGE`** = `'image'`
- **`VIDEO`** = `'video'`
- **`AUDIO`** = `'audio'`
- **`NUMPY`** = `'numpy'`
- **`UNKNOWN`** = `'unknown'`

## class `FileTypeDetectionResult`

Result of file type detection.

Decorators: `dataclass`

- **`detected_type`** = `DetectedFileType`
- **`confidence`** = `float`
- **`detection_method`** = `str`
- **`header_columns`** = `Optional[List[str]]`
- **`delimiter`** = `str`
- **`has_header`** = `bool`
- **`is_csi`** = `bool`
- **`csi_data_column`** = `Optional[str]`
- **`csi_array_length`** = `Optional[int]`
- **`statistics`** = `Dict[str, Any]`
- **`errors`** = `List[str]`
- **`warnings`** = `List[str]`

### `to_dict(self) -> Dict[str, Any]`

## class `BrainFileMetadata`

Metadata schema for files in Brain.

This metadata is created by Brain when files are uploaded or scanned.
It includes auto-detected information plus user-fillable fields.

Decorators: `dataclass`

- **`file_id`** = `str`
- **`filename`** = `str`
- **`detected_type`** = `str`
- **`detection_confidence`** = `float`
- **`file_extension`** = `str`
- **`file_size`** = `int`
- **`file_hash`** = `str`
- **`created_at`** = `str`
- **`modified_at`** = `str`
- **`uploaded_at`** = `str`
- **`header_columns`** = `Optional[List[str]]`
- **`delimiter`** = `str`
- **`has_header`** = `bool`
- **`is_csi`** = `bool`
- **`csi_array_length`** = `Optional[int]`
- **`num_subcarriers`** = `Optional[int]`
- **`total_lines`** = `int`
- **`valid_lines`** = `int`
- **`invalid_lines`** = `int`
- **`valid_percentage`** = `float`
- **`labels`** = `List[str]`
- **`primary_label`** = `str`
- **`description`** = `str`
- **`subject_id`** = `str`
- **`environment`** = `str`
- **`activity`** = `str`
- **`assigned_datasets`** = `List[str]`
- **`thoth_metadata_file`** = `Optional[str]`
- **`has_thoth_metadata`** = `bool`
- **`schema_version`** = `str`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Dict[str, Any]) -> 'BrainFileMetadata'`

`@classmethod`

### `save(self, path: Path) -> bool`

Save metadata to JSON file.

### `load(cls, path: Path) -> Optional['BrainFileMetadata']`

`@classmethod`

Load metadata from JSON file.

## Functions

### `detect_file_type(content: bytes, filename: str, read_bytes: int = 8192) -> FileTypeDetectionResult`

Detect file type based on extension and content analysis.

This function does NOT use filename conventions (like csi_*, imu_*).
Instead, it uses:
1. File extension to narrow down possibilities
2. First-line/header analysis for CSV files
3. Content pattern matching for JSON files

Args:
    content: File content bytes
    filename: Filename (used for extension only)
    read_bytes: Number of bytes to read for analysis
    
Returns:
    FileTypeDetectionResult with detected type and metadata

### `create_brain_metadata(content: bytes, filename: str, file_path: Optional[str] = None, thoth_metadata: Optional[Dict[str, Any]] = None) -> BrainFileMetadata`

Create Brain metadata for a file by analyzing its content.

Args:
    content: File content bytes
    filename: Filename
    file_path: Optional full file path for timestamp extraction
    thoth_metadata: Optional metadata from thoth device (.meta.json)
    
Returns:
    BrainFileMetadata with auto-detected and user-fillable fields

### `get_metadata_filename(data_filename: str) -> str`

Get the Brain metadata filename for a data file.

Args:
    data_filename: Data file name
    
Returns:
    Metadata filename (e.g., "myfile.brain.json")

### `get_thoth_metadata_filename(data_filename: str) -> str`

Get the thoth metadata filename for a data file.

Args:
    data_filename: Data file name
    
Returns:
    Thoth metadata filename (e.g., "myfile.meta.json")

### `validate_thoth_metadata(metadata_path: Path) -> Tuple[bool, Optional[Dict[str, Any]], List[str]]`

Validate a thoth metadata file.

Thoth metadata files (.meta.json) are required for files in thoth/data.
Files without metadata are considered invalid.

Args:
    metadata_path: Path to .meta.json file
    
Returns:
    Tuple of (is_valid, metadata_dict, errors)

### `scan_thoth_data_directory(data_path: str, require_metadata: bool = True) -> List[Dict[str, Any]]`

Scan thoth/data directory for files with their metadata.

Args:
    data_path: Path to thoth/data directory
    require_metadata: If True, only return files with valid .meta.json
    
Returns:
    List of file info dictionaries

## Internal functions

### `_detect_csv_type(content: bytes, filename: str, read_bytes: int = 8192) -> FileTypeDetectionResult`

Detect CSV file type by analyzing the first line (header).

CSI files have a specific header:
type,seq,mac,rssi,rate,noise_floor,fft_gain,agc_gain,channel,local_timestamp,sig_len,rx_state,len,first_word,data

General CSV files have arbitrary headers where each column is a feature.

### `_is_csi_header(header_columns: List[str]) -> bool`

Check if header columns match CSI format.

CSI header must start with: type,seq,mac,rssi,rate,noise_floor,fft_gain,agc_gain,channel,local_timestamp,sig_len,rx_state,len,first_word,data

### `_analyze_csi_content(content: bytes, lines: List[str], delimiter: str) -> Dict[str, Any]`

Analyze CSI file content to extract statistics.

CSI data format:
- Each row has metadata columns + a 'data' column
- The 'data' column contains an array like [imag1,real1,imag2,real2,...] with 128 numbers

### `_analyze_general_csv(content: bytes, lines: List[str], header_columns: List[str], delimiter: str) -> Dict[str, Any]`

Analyze general CSV file to extract column types and statistics.

Each column is treated as a feature. Column types are auto-detected:
- numeric (float/int)
- categorical
- timestamp
- string

### `_detect_column_type(values: List[str]) -> str`

Detect the type of a column based on sample values.

### `_detect_json_type(content: bytes, filename: str, read_bytes: int = 8192) -> FileTypeDetectionResult`

Detect JSON file type by analyzing content structure.

IMU files typically have:
- Array of samples with accel_x, accel_y, accel_z, gyro_x, gyro_y, gyro_z
- Or nested structure with imu.accel.x, imu.gyro.x, etc.
