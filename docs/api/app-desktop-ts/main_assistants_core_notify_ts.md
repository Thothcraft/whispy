# `notify.ts`

<small>`main/assistants/core/notify.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/assistants/core/notify.ts)</small>

## type `ThrottleDecision =`

## type `NotificationDeliverySlot =`

## type `ThrottleInput =`

## class `NotificationThrottle`

The two clocks. Mutated only by `record`.

### `decide(input: ThrottleInput)`

### `record(assistantId: string, now: number)`

### `tryAllow(input: ThrottleInput)`

### `reserve(input: ThrottleInput)`

### `commit(slot: NotificationDeliverySlot)`

### `cancel(slot: NotificationDeliverySlot)`
