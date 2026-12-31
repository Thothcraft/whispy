# `ble_radio.c`

<small>`thoth_csi/main/ble_radio.c` (c) · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/esp32/firmware/thoth_csi/main/ble_radio.c)</small>

## struct `ble_gap_disc_params p =`

## struct `ble_hs_adv_fields fields =`

## struct `ble_gap_adv_params ap =`

## Functions

### `ble_seen_recently(const uint8_t *addr)`

### `to_hex(const uint8_t *in, int n, char *out)`

------------------------------------------------------------------
observer
------------------------------------------------------------------

### `ble_gap_scan_cb(struct ble_gap_event *event, void *arg)`

### `ble_start_scan(void)`

### `ble_start_advertising(void)`

------------------------------------------------------------------
identity advertisement
------------------------------------------------------------------

### `on_sync(void)`

------------------------------------------------------------------
host task + duty-cycle supervisor
------------------------------------------------------------------

### `on_reset(int reason)`

### `ble_host_task(void *param)`

### `ble_duty_task(void *arg)`

### `scan_ble_init(void)`
