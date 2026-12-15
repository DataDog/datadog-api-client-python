# Experiments

Distribution `datadog-api-client-experiments`, imported as `datadog_api_client_experiments`.

## Description

Experiments, metrics, subject types, SQL models and protocols.

Create and manage experiments, metrics, subject types, SQL models, and protocols.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-experiments
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_experiments.v2.api.experiments_api import ExperimentsApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = ExperimentsApi(api_client)
    response = api_instance.list_experiments()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
