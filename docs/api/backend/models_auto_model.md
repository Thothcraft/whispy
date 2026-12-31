# `models.auto_model`

<small>`models/auto_model.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/auto_model.py)</small>

Auto realtime-voice model selection — response shape for /v1/auto/model-pick.

Source of truth for the model-pick response schema; routers/auto_model.py builds
the dict matching these fields. The daily-cached pick is derived from
Artificial Analysis (https://artificialanalysis.ai/) quality/speed data.

## class `AutoModelPick(BaseModel)`

Current best realtime-voice provider for 'Auto' users (daily-cached).

- **`provider`** = `str`
- **`updated_at`** = `float`
- **`detail`** = `dict[str, Any]`
- **`attribution`** = `str`
