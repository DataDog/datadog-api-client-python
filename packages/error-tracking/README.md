# Error Tracking

Distribution `datadog-api-client-error-tracking`, imported as `datadog_api_client_error_tracking`.

## Description

Error Tracking issues.

View and manage issues within Error Tracking. See the [Error Tracking page](https://docs.datadoghq.com/error_tracking/) for more information.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-error-tracking
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_error_tracking.v2.api.error_tracking_api import ErrorTrackingApi

configuration = Configuration()
configuration.unstable_operations["list_error_tracking_skip_reasons"] = True
with ApiClient(configuration) as api_client:
    api_instance = ErrorTrackingApi(api_client)
    response = api_instance.list_error_tracking_skip_reasons()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
