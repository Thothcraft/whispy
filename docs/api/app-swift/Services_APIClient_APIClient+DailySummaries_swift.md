# `APIClient+DailySummaries.swift`

<small>`Services/APIClient/APIClient+DailySummaries.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+DailySummaries.swift)</small>

## struct `DailySummaryRecord : Decodable, Identifiable, Equatable`

One generated daily summary, as served by `GET /v1/users/daily-summaries`.

Mirrors the backend's `DailySummaryResponse` (`backend/routers/users.py`). Every field is
optional on the wire; the desktop only renders what is present. Dates stay as the backend's
strings: `date` is `YYYY-MM-DD` and `createdAt` is ISO 8601, and neither needs arithmetic here.

## struct `Stats : Decodable, Equatable`

## enum `CodingKeys : String, CodingKey`

## struct `ActionItem : Decodable, Equatable`

## enum `CodingKeys : String, CodingKey`

## struct `Highlight : Decodable, Equatable`

## enum `CodingKeys : String, CodingKey`

## struct `UnresolvedQuestion : Decodable, Equatable`

A question the day left open. `conversation_id` points at the conversation that raised it.

## enum `CodingKeys : String, CodingKey`

## struct `DecisionMade : Decodable, Equatable`

A decision the day settled. `conversation_id` points at the conversation that produced it.

## enum `CodingKeys : String, CodingKey`

## struct `KnowledgeNugget : Decodable, Equatable`

One learning from the day, as LLM prose. Unlike `LearnedMemory` it addresses no memory row,
so it renders as text with an optional source link and nothing more.

## enum `CodingKeys : String, CodingKey`

## struct `LearnedMemory : Decodable, Equatable`

One memory the day actually produced, addressed by its canonical id.

This is the identity `knowledge_nuggets` never had. `knowledge_nuggets` is LLM prose about
the day; a `LearnedMemory` is a row in the memory store, so the card can show what Omi
actually stored and the owner can accept, reject, or correct it through the existing memory
endpoints. Review state (`user_review` / `edited`) is deliberately *not* on the wire here:
clients read it live from the memory, so a vote on the phone shows on the Mac.

## enum `CodingKeys : String, CodingKey`

## enum `CodingKeys : String, CodingKey`

## struct `DailySummariesListResponse : Decodable`

## extension `APIClient`

### `getDailySummaries(limit: Int = 7)`

Newest-first daily summaries for the signed-in user. The backend caps `limit` at 100.

### `getDailySummary(id: String)`

One recap by id. The recap route persists identity only, so the page it
opens re-reads the record by id — a relaunch onto the route re-fetches
rather than restoring stale text.

### `createDailySummary(date: String)`

Generate (or return) a recap for a local calendar date. No push is sent.

### `regenerateDailySummary(id: String)`

Re-run summary generation for an existing recap and overwrite it in place. No push.

## struct `Body : Encodable`

## struct `EmptyBody : Encodable`
