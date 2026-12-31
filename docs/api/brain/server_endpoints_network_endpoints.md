# `server.endpoints.network_endpoints`

<small>`server/endpoints/network_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/network_endpoints.py)</small>

Network Management Endpoints for Thoth Device.

This module handles network configuration including:
- WiFi setup via captive portal
- Network status monitoring
- Connection management

## class `WiFiConfig(BaseModel)`

WiFi configuration parameters.

- **`ssid`** = `str`
- **`password`** = `str`
- **`security`** = `str`
- **`auto_connect`** = `bool`
- **`hidden`** = `bool`

## class `NetworkStatus(BaseModel)`

Current network status.

- **`connected`** = `bool`
- **`ssid`** = `Optional[str]`
- **`ip_address`** = `Optional[str]`
- **`mac_address`** = `Optional[str]`
- **`signal_strength`** = `Optional[int]`
- **`link_speed`** = `Optional[int]`
- **`gateway`** = `Optional[str]`
- **`dns_servers`** = `List[str]`

## class `NetworkScan(BaseModel)`

Available WiFi networks.

- **`ssid`** = `str`
- **`bssid`** = `str`
- **`signal_strength`** = `int`
- **`security`** = `str`
- **`frequency`** = `int`
- **`channel`** = `int`

## class `CaptivePortalConfig(BaseModel)`

Captive portal configuration.

- **`enabled`** = `bool`
- **`portal_name`** = `str`
- **`timeout`** = `int`
- **`redirect_url`** = `Optional[str]`

## Functions

### `get_network_interface(interface: str = 'wlan0') -> Dict[str, Any]`

Get network interface information.

In production, this would use system calls to get actual network info.

### `scan_wifi_networks() -> List[Dict[str, Any]]`

Scan for available WiFi networks.

In production, this would use iwlist or nmcli to scan networks.

### `configure_wifi_connection(config: WiFiConfig) -> bool`

Configure WiFi connection using system tools.

In production, this would use nmcli or wpa_supplicant to configure WiFi.

### `start_captive_portal(config: CaptivePortalConfig) -> bool`

Start captive portal for WiFi configuration.

In production, this would:
1. Start hostapd for AP mode
2. Configure dnsmasq for DHCP
3. Set up iptables for captive portal redirect

### `async configure_wifi(config: WiFiConfig)`

`@router.post('/network/wifi', response_model=StandardResponse)`

Configure WiFi connection via captive portal or API.

Sets up WiFi credentials and connects to the specified network.
Supports WPA2, WPA3, and open networks.

### `async get_network_status(interface: str = Query('wlan0', description='Network interface'))`

`@router.get('/network/status', response_model=NetworkStatus)`

Get current network connection status.

Returns detailed information about the active network connection including:
- Connection state
- IP address
- Signal strength
- Link speed

### `async scan_networks()`

`@router.get('/network/scan', response_model=List[NetworkScan])`

Scan for available WiFi networks.

Returns a list of detected networks with signal strength and security info.

### `async manage_captive_portal(config: CaptivePortalConfig)`

`@router.post('/network/captive-portal', response_model=StandardResponse)`

Start or stop the captive portal for WiFi configuration.

The captive portal provides a web interface for configuring WiFi
when no network connection is available.

### `async get_saved_networks()`

`@router.get('/network/saved', response_model=Dict[str, Any])`

Get list of saved WiFi networks.

Returns all configured networks with their settings (passwords excluded).

### `async forget_network(ssid: str)`

`@router.delete('/network/wifi/{ssid}', response_model=StandardResponse)`

Remove a saved WiFi network configuration.

Forgets the network and removes stored credentials.

### `async reconnect_network(ssid: Optional[str] = None)`

`@router.post('/network/reconnect', response_model=StandardResponse)`

Reconnect to a WiFi network.

If SSID is provided, connects to that specific network.
Otherwise, attempts to connect to the best available saved network.
