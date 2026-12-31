# `models.open_loops`

<small>`models/open_loops.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/open_loops.py)</small>

Open-loop Review card wire contract shared with the mobile client.

Only what the card writer renders for the owner crosses the wire: the
self-contained question and context line. Loop ids, ranking values, task links
and other store internals stay server-side.

## class `OpenLoopCard(BaseModel)`

- **`card_id`** = `str`
- **`date`** = `str`
- **`question`** = `str`
- **`context_line`** = `str`

## class `OpenLoopCardsResponse(BaseModel)`

- **`cards`** = `list[OpenLoopCard]`

## class `OpenLoopAnswerRequest(BaseModel)`

- **`action`** = `OpenLoopAction`

## class `OpenLoopAnswerResponse(BaseModel)`

- **`card_id`** = `str`
- **`date`** = `str`
- **`state`** = `OpenLoopAnswerState`
