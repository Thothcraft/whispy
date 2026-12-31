# `zb_radio.c`

<small>`thoth_csi/main/zb_radio.c` (c) · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/esp32/firmware/thoth_csi/main/zb_radio.c)</small>

## Functions

### `zb_parse(const uint8_t *f, int len, zb_hdr_t *h)`

### `zb_rx_task(void *arg)`

### `esp_ieee802154_receive_sfd_done(void)`

### `esp_ieee802154_transmit_sfd_done(uint8_t *frame)`

### `esp_ieee802154_energy_detect_done(int8_t power)`

### `esp_ieee802154_receive_at_done(void)`

### `zb_broadcast(const uint8_t *payload, uint8_t len)`

---- TX -------------------------------------------------------------

### `zb_console_cmd(const char *line)`

---- console --------------------------------------------------------

### `zb_sweep_task(void *arg)`

---- role entry -----------------------------------------------------

### `zb_role_run(void)`
