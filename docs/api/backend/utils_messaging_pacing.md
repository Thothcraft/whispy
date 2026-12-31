# `utils.messaging.pacing`

<small>`utils/messaging/pacing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/pacing.py)</small>

Redis server-clock pacing shared by all instances using one Telegram bot.

**`_RESERVE`** = `"\nlocal clock = redis.call('TIME')\nlocal now = tonumber(clock[1]) + tonumber(clock[2]) / 1000000\nlocal global = tonum`


## Functions

### `reserve(bot, chat)`

### `async pace(bot, chat, sleep)`

Return False on Redis outage so the adapter applies its local limiter.
