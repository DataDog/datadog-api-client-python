# Sensitive Data Scanner

Distribution `datadog-api-client-sensitive-data-scanner`, imported as `datadog_api_client_sensitive_data_scanner`.

## Description

Scanning groups, rules and standard patterns.

Create, update, delete, and retrieve sensitive data scanner groups and rules. See the [Sensitive Data Scanner page](https://docs.datadoghq.com/sensitive_data_scanner/) for more information.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-sensitive-data-scanner
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_sensitive_data_scanner.v2.api.sensitive_data_scanner_api import SensitiveDataScannerApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = SensitiveDataScannerApi(api_client)
    response = api_instance.list_scanning_groups()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
