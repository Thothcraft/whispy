# `readOnlySql.ts`

<small>`main/assistants/core/readOnlySql.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/assistants/core/readOnlySql.ts)</small>

## type `SqlToken =`

## Functions

### `tokenizeSql(sql: string)`

### `collectTables(toks: SqlToken[])`

### `stripForScan(sql: string)`

### `matchParen(toks: SqlToken[], openIdx: number)`

### `bodyHasBoundingLimit(body: SqlToken[])`

### `recursiveCteListIsUnbounded(toks: SqlToken[], start: number)`

### `hasUnboundedRecursiveCte(toks: SqlToken[])`

### `fromHasCommaJoin(toks: SqlToken[], fromIdx: number)`

### `onPredicateIsConstant(toks: SqlToken[], onIdx: number)`

### `joinLacksPredicate(toks: SqlToken[], joinIdx: number)`

### `hasCartesianJoin(toks: SqlToken[])`

### `rejectProjectedLocalTime(sql: string)`

### `cellToString(v: unknown)`

### `escapeLikeTerm(term: string)`

### `sqlStringLiteral(raw: string)`

A SQL single-quoted string literal for `raw` (embedded quotes doubled).

### `scanLeadingWith(sql: string)`
