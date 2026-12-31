# `models.trend`

<small>`models/trend.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/trend.py)</small>

## class `TrendEnum(str, Enum)`

- **`ceo`** = `'ceo'`
- **`company`** = `'company'`
- **`software_product`** = `'software_product'`
- **`hardware_product`** = `'hardware_product'`
- **`ai_product`** = `'ai_product'`

## class `TrendType(str, Enum)`

- **`best`** = `'best'`
- **`worst`** = `'worst'`

## class `Trend(BaseModel)`

- **`category`** = `TrendEnum`
- **`type`** = `TrendType`
- **`topics`** = `List[str]`
