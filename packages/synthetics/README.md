# Synthetic Monitoring

Distribution `datadog-api-client-synthetics`, imported as `datadog_api_client_synthetics`.

## Description

Synthetic tests, global variables, private locations, results and DEM journeys.

Manage Digital Experience Monitoring journeys.

Synthetic tests use simulated requests and actions so you can monitor the availability and performance of systems and applications. Datadog supports the following types of synthetic tests:
- [API tests](https://docs.datadoghq.com/synthetics/api_tests/)
- [Browser tests](https://docs.datadoghq.com/synthetics/browser_tests)
- [Network Path tests](https://docs.datadoghq.com/synthetics/network_path_tests/)
- [Mobile Application tests](https://docs.datadoghq.com/synthetics/mobile_app_testing)
You can use the Datadog API to create, manage, and organize tests and test suites programmatically.
For more information, see the [Synthetic Monitoring documentation](https://docs.datadoghq.com/synthetics/).

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-synthetics
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_synthetics.v2.api.dem_api import DEMApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = DEMApi(api_client)
    response = api_instance.create_journey()  # parameters
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
