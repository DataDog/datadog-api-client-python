# Host Monitoring

Distribution `datadog-api-client-host-monitoring`, imported as `datadog_api_client_host_monitoring`.

## Description

Hosts, host tags and processes.

The processes API allows you to query processes data for your organization. See the [Live Processes page](https://docs.datadoghq.com/infrastructure/process/) for more information.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-host-monitoring
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_host_monitoring.v2.api.processes_api import ProcessesApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = ProcessesApi(api_client)
    response = api_instance.list_processes()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
