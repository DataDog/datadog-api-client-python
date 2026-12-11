# Saved Widgets

Distribution `datadog-api-client-widgets`, imported as `datadog_api_client_widgets`.

## Description

Saved widgets for reports and analytics, selected by experience type.

Create, read, update, and delete saved widgets. Widgets are reusable
visualization components stored independently from any dashboard or notebook,
partitioned by experience type and identified by a UUID.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-widgets
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_widgets.v2.api.widgets_api import WidgetsApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = WidgetsApi(api_client)
    response = api_instance.search_widgets(experience_type=...)
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
