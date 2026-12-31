# `models.task`

<small>`models/task.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/task.py)</small>

## class `TaskActionProvider(str, Enum)`

- **`HUME`** = `'hume'`

## class `TaskAction(str, Enum)`

- **`HUME_MERSURE_USER_EXPRESSION`** = `'hume_mersure_user_expression'`

## class `TaskStatus(str, Enum)`

- **`PROCESSING`** = `'processing'`
- **`DONE`** = `'done'`
- **`ERROR`** = `'error'`

## class `Task(BaseModel)`

- **`id`** = `str`
- **`action`** = `TaskAction`
- **`status`** = `TaskStatus`
- **`created_at`** = `datetime`
- **`executed_at`** = `Optional[datetime]`
- **`updated_at`** = `Optional[datetime]`
- **`request_id`** = `Optional[str]`
- **`memory_id`** = `Optional[str]`
- **`user_uid`** = `Optional[str]`
