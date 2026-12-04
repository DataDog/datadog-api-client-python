# Status Pages

Distribution `datadog-api-client-status-pages`, imported as `datadog_api_client_status_pages`.

## Description

Status pages, components, degradations, maintenances, their templates and email access policies.

Manage your status pages and communicate service disruptions to stakeholders via Datadog's API. See the [Status Pages documentation](https://docs.datadoghq.com/incident_response/status_pages/) for more information.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-status-pages
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_status_pages.v2.api.status_pages_api import StatusPagesApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = StatusPagesApi(api_client)
    response = api_instance.list_status_pages()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
