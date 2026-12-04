# Observability Pipelines

Distribution `datadog-api-client-observability-pipelines`, imported as `datadog_api_client_observability_pipelines`.

## Description

Observability Pipelines configurations.

Observability Pipelines allows you to collect and process logs within your own infrastructure, and then route them to downstream integrations.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-observability-pipelines
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_observability_pipelines.v2.api.observability_pipelines_api import ObservabilityPipelinesApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = ObservabilityPipelinesApi(api_client)
    response = api_instance.list_pipelines()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
