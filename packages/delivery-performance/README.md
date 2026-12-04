# Delivery Performance

Distribution `datadog-api-client-delivery-performance`, imported as `datadog_api_client_delivery_performance`.

## Description

Deployment and incident events for DORA metrics, and AI Impact.

Search, send, or delete events for Delivery Performance (formerly DORA Metrics) to measure and improve your software delivery performance. See the [Delivery Performance page](https://docs.datadoghq.com/delivery_performance/) for more information.

**Note**: Delivery Performance is not available in the US1-FED site.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-delivery-performance
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_delivery_performance.v2.api.delivery_performance_api import DeliveryPerformanceApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = DeliveryPerformanceApi(api_client)
    api_instance.create_ai_impact_user_activity()  # parameters
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
