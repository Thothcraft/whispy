# `net_dash.c`

<small>`thoth_csi/main/net_dash.c` (c) · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/esp32/firmware/thoth_csi/main/net_dash.c)</small>

## Functions

### `nvs_str(const char *key, char *out, size_t len)`

-- NVS helpers -------------------------------------------------------

### `nvs_put_str(const char *key, const char *val)`

### `restart_soon(void)`

### `net_name_init(void)`

-- identity ------------------------------------------------------------

### `net_wifi_configured(void)`

### `net_sweep_enabled(void)`

### `net_sweep_channels(uint8_t *out, int max)`

### `dash_get(httpd_req_t *r)`

### `status_get(httpd_req_t *r)`

### `http_up(void)`

### `mdns_up(void)`

### `join_worker(void *arg)`

### `net_dash_start(const char *role)`

### `net_console_cmd(const char *line)`

-- console -------------------------------------------------------------
