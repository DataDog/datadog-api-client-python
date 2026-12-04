# Data Quality Monitoring

Distribution `datadog-api-client-data-quality-monitoring`, imported as `datadog_api_client_data_quality_monitoring`.

## Description

Data Observability monitor runs.

Manage and run data observability monitors.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-data-quality-monitoring
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_data_quality_monitoring.v2.api.data_observability_api import DataObservabilityApi

configuration = Configuration()
configuration.unstable_operations["get_data_observability_monitor_run_status"] = True
with ApiClient(configuration) as api_client:
    api_instance = DataObservabilityApi(api_client)
    response = api_instance.get_data_observability_monitor_run_status()  # parameters
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
