# `routers.budget_choice`

<small>`routers/budget_choice.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/budget_choice.py)</small>

At-cap choice API. Dark until the server flag, client capability, and cohort admit it.

## class `BudgetChoiceRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`period`** = `str`
- **`choice`** = `Literal['on_device', 'upgrade']`
- **`dont_ask_again`** = `StrictBool`

## class `BudgetChoiceRecord(BudgetChoiceRequest)`

## class `BudgetChoiceResponse(BaseModel)`

- **`period`** = `str`
- **`state`** = `Literal['managed', 'unavailable', 'on_device', 'held_pending_choice']`
- **`choice`** = `BudgetChoiceRecord | None`
- **`ask`** = `bool`

## class `BudgetChoiceWriteResponse(BaseModel)`

- **`period`** = `str`
- **`choice`** = `BudgetChoiceRecord`
- **`ask`** = `Literal[False]`

## Functions

### `require_capability(x_omi_held_content: str | None = Header(None, alias=HELD_CONTENT_CAPABILITY)) -> None`

### `async get_budget_choice(uid: str = Depends(choice_uid), x_app_platform: str | None = Header(None, alias='X-App-Platform'))`

`@router.get('/v1/users/budget-choice', response_model=BudgetChoiceResponse, dependencies=[Depends(require_capability)])`

### `async put_budget_choice(body: BudgetChoiceRequest, uid: str = Depends(choice_uid), x_app_platform: str | None = Header(None, alias='X-App-Platform'))`

`@router.put('/v1/users/budget-choice', response_model=BudgetChoiceWriteResponse, dependencies=[Depends(require_capability)])`

## Internal functions

### `_guard(uid: str) -> None`
