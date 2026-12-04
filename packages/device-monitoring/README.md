# Device Monitoring

Distribution `datadog-api-client-device-monitoring`, imported as `datadog_api_client_device_monitoring`.

## Description

End-user devices reported by the Datadog Agent, with their health, hardware and connectivity attributes.

Inspect devices reported by the Datadog Agent on end-user laptops, desktops,
and mobile devices, including their health, hardware, and connectivity attributes.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-device-monitoring
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_device_monitoring.v2.api.end_user_device_monitoring_api import EndUserDeviceMonitoringApi

configuration = Configuration()
configuration.unstable_operations["get_eudm_devices"] = True
with ApiClient(configuration) as api_client:
    api_instance = EndUserDeviceMonitoringApi(api_client)
    response = api_instance.get_eudm_devices()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
