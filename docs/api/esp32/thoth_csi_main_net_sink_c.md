# `net_sink.c`

<small>`thoth_csi/main/net_sink.c` (c) · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/esp32/firmware/thoth_csi/main/net_sink.c)</small>

## struct `sockaddr_in addr =`

## Functions

### `sink_nvs_str(const char *key, char *out, size_t len)`

### `sink_nvs_put(const char *key, const char *val)`

### `net_sink_clients(void)`

### `net_sink_write(const char *line, int len)`

### `sink_client_done(sink_client_t *cl)`

### `sink_writer_task(void *arg)`

### `sink_accept_task(void *arg)`

### `net_sink_set(const char *ip, uint16_t port)`

### `net_sink_configured(void)`

### `net_sink_stats(uint32_t *lines, uint32_t *errs)`

### `net_sink_start(void)`
