# `whispy.whispy.processors.rules`

<small>`whispy/whispy/processors/rules.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/processors/rules.py)</small>

RuleProcessor — one validated rule schema (§36).

Rule schema::

    {
        "name": "radar-occupancy",
        "processor": "rule",
        "sensor": "radar",
        "rules": [
            {"when": "snr_mean > 12 and energy > 0.4", "label": "occupied",
             "confidence": 0.9},
            {"when": "rms_accel > 3.8 or peak_snr > 24.0", "label": "alert"}
        ],
        "else": "empty",
        "params": {"snr_threshold": 12.0}
    }

Compound expressions support ``and`` / ``or`` / ``not`` and parentheses.
Only features actually computable from the window are usable — unknown
features make the rule non-matching rather than silently zero.

**`_OPS`** = `{'>': operator.gt, '>=': operator.ge, '<': operator.lt, '<=': operator.le, '==': operator.eq, '!=': operator.ne}`

**`_TOKEN_RE`** = `re.compile('\n    \\s*(?P<tok>\n        >=|<=|==|!=|>|<            # comparison\n      | \\( | \\)                    # `

**`_CMP`** = `set(_OPS)`


## class `_ExprError(ValueError)` *(internal)*

## class `_Parser` *(internal)*

Recursive-descent parser: or → and → not → comparison → atom.

### `__init__(self, tokens: List[str], resolve)`

### `parse(self) -> bool`

**Internal methods**

### `_peek(self) -> Optional[str]`

### `_next(self) -> str`

### `_parse_or(self) -> bool`

### `_parse_and(self) -> bool`

### `_parse_not(self) -> bool`

### `_parse_comparison(self) -> bool`

### `_parse_atom(self) -> float`

## class `RuleProcessor(Processor)`

Evaluates validated rule expressions against window features.

### `__init__(self, config: Dict[str, Any], meta: Optional[ProcessorMeta] = None)`

### `metadata(self) -> ProcessorMeta`

### `configure(self, config: Dict[str, Any]) -> None`

### `predict(self, window: SensorWindow) -> Prediction`

**Internal methods**

### `_compile(expr: str) -> List[str]`

`@staticmethod`

### `_resolve(self, token: str, features: WindowFeatures) -> float`

### `_eval(self, expr: str, features: WindowFeatures) -> bool`

## Internal functions

### `_tokenize(expr: str) -> List[str]`
