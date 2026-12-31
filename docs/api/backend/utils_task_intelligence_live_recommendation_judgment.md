# `utils.task_intelligence.live_recommendation_judgment`

<small>`utils/task_intelligence/live_recommendation_judgment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/live_recommendation_judgment.py)</small>

Live-model adapter for the separately versioned What Matters Now judgment.

## class `JudgmentOutput(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`selections`** = `list[JudgmentSelection]`

## class `LiveRecommendationJudgment`

One structured call over a deterministically filtered shortlist.

### `__init__(self, llm_provider: Callable[[], Any]) -> None`

### `judge(self, subjects: list[EvaluationSubject]) -> list[JudgmentSelection]`
