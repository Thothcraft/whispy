# `scan_radio.c`

<small>`thoth_csi/main/scan_radio.c` (c) · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/esp32/firmware/thoth_csi/main/scan_radio.c)</small>

## Functions

### `count_output_drop(void)`

### `scan_logf(const char *fmt, ...)`

------------------------------------------------------------------
output path
------------------------------------------------------------------

### `scan_serial_write(const char *line, int n)`

### `scan_output_task(void *arg)`

### `scan_output_init(void)`

### `scan_emit_self(const char *role)`

### `seen_recently(const uint8_t *mac, uint32_t min_ms)`

### `find_ssid(const uint8_t *ies, int len, char *out, int out_sz)`

------------------------------------------------------------------
802.11 parsing
------------------------------------------------------------------

### `wifi_promiscuous_cb(void *buf, wifi_promiscuous_pkt_type_t type)`

### `sweep_task(void *arg)`

### `scan_wifi_init(void)`
