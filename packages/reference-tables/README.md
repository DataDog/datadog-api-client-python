# Reference Tables

Distribution `datadog-api-client-reference-tables`, imported as `datadog_api_client_reference_tables`.

## Description

Reference tables and their rows.

View and manage Reference Tables in your organization.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-reference-tables
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_reference_tables.v2.api.reference_tables_api import ReferenceTablesApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = ReferenceTablesApi(api_client)
    response = api_instance.batch_rows_query()  # parameters
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
