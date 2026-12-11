# Metrics

Distribution `datadog-api-client-metrics`, imported as `datadog_api_client_metrics`.

## Description

Metric submission, queries, metadata, tag configurations and service checks.

The metrics endpoint allows you to:

- Post metrics data so it can be graphed on Datadog’s dashboards
- Query metrics from any time period (timeseries and scalar)
- Modify tag configurations for metrics
- View tags and volumes for metrics

**Note**: A graph can only contain a set number of points
and as the timeframe over which a metric is viewed increases,
aggregation between points occurs to stay below that set number.

The Post, Patch, and Delete `manage_tags` API methods can only be performed by
a user who has the `Manage Tags for Metrics` permission.

See the [Metrics page](https://docs.datadoghq.com/metrics/) for more information.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-metrics
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_metrics.v2.api.metrics_api import MetricsApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = MetricsApi(api_client)
    response = api_instance.list_tag_configurations()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
