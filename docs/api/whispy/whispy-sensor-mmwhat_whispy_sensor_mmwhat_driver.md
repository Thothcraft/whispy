# `whispy-sensor-mmwhat.whispy_sensor_mmwhat.driver`

<small>`whispy-sensor-mmwhat/whispy_sensor_mmwhat/driver.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-sensor-mmwhat/whispy_sensor_mmwhat/driver.py)</small>

**`RET_VAL_OK`** = `0`

**`RET_VAL_ERR`** = `-1`


## class `BGT60TR13C`

### `__init__(self, spi_bus = 0, spi_dev = 0, spi_speed = 10000000, rst_pin = 12, irq_pin = 25, version = 0, save_to_file = None, strict_gpio = False)`

### `set_fifo_parameters(self, num_samples_per_frame, num_samples_irq, num_sampler_per_burst)`

### `__set_reg(self, reg_addr, data)`

### `__get_reg(self, reg_addr)`

### `__get_fifo_data(self, num_samples)`

### `check_chip_id(self)`

### `load_register_config_file(self, file_name)`

### `start(self, save_file_name = None)`

### `stop(self)`

### `close(self)`

### `soft_reset(self, reset_type)`

### `hard_reset(self)`

### `__set_fifo_limit(self, num_samples)`

### `print_gsr_reg(self)`

### `check_gsr_reg(self)`

### `__fifo_fill_level(self)`

Current FIFO fill in samples, or -1 when the read fails.

### `__data_collection(self)`

### `__del__(self)`

**Internal methods**

### `_try_claim_gpio(claim_fn, pins, label)`

`@staticmethod`

### `_claim_output_gpio(self, preferred_pin, fallback_pins, label)`

### `_claim_input_gpio(self, preferred_pin, fallback_pins, label)`
