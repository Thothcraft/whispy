# `utils.other.hume`

<small>`utils/other/hume.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/hume.py)</small>

## class `HumePredictionEmotionResponseModel`

### `__init__(self, name: str, score: float) -> None`

### `from_dict(cls, data: Dict[str, Any]) -> 'HumePredictionEmotionResponseModel'`

`@classmethod`

### `to_dict(self) -> Dict[str, Any]`

### `to_multi_dict(cls, emotions: List['HumePredictionEmotionResponseModel']) -> List[Dict[str, Any]]`

`@classmethod`

## class `HumeJobModelPredictionResponseModel`

### `__init__(self, time: Tuple[float, float], emotions: Optional[List[HumePredictionEmotionResponseModel]] = None) -> None`

### `get_top_emotion_names(cls, emotions: Optional[List[HumePredictionEmotionResponseModel]] = None, k: int = 5, peak_threshold: float = 0.7) -> List[str]`

`@classmethod`

### `from_dict(cls, data: Dict[str, Any]) -> 'HumeJobModelPredictionResponseModel'`

`@classmethod`

### `from_multi_dict(cls, prediction_model: str, data: Dict[str, Any]) -> List['HumeJobModelPredictionResponseModel']`

`@classmethod`

## class `HumeJobCallbackModel`

### `__init__(self, job_id: Optional[str], status: Optional[str], predictions: Optional[List[HumeJobModelPredictionResponseModel]] = None) -> None`

### `from_dict(cls, prediction_model: str, data: Dict[str, Any]) -> 'HumeJobCallbackModel'`

`@classmethod`

## class `HumeJobResponseModel`

### `__init__(self, id: Optional[str]) -> None`

### `from_dict(cls, data: Dict[str, Any]) -> 'HumeJobResponseModel'`

`@classmethod`

## class `HumeClient`

Implementation of the Hume APIs.

This abstract class provides a Python interface to all Hume APIs.

### `__init__(self, api_key: Optional[str], callback_url: Optional[str]) -> None`

### `request_user_expression_mersurement(self, urls: List[str]) -> Dict[str, Any]`

## Functions

### `get_hume() -> HumeClient`
