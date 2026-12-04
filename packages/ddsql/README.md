# DDSQL

Distribution `datadog-api-client-ddsql`, imported as `datadog_api_client_ddsql`.

## Description

DDSQL tabular queries.

Execute DDSQL queries against the Datadog data catalog and poll for their results.
Queries are dispatched asynchronously: the initial request may return a `running` state with
a `query_id`, and clients poll the fetch endpoint until the response transitions to
`completed` with a column-major result set.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-ddsql
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_ddsql.v2.api.ddsql_api import DDSQLApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = DDSQLApi(api_client)
    response = api_instance.execute_ddsql_tabular_query()  # parameters
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
