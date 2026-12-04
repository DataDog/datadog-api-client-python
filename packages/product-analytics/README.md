# Product Analytics

Distribution `datadog-api-client-product-analytics`, imported as `datadog_api_client_product_analytics`.

## Description

Product Analytics queries and audience management.

Send server-side events to Product Analytics. Server-Side Events Ingestion allows you to collect custom events
from any server-side source, and retains events for 15 months. Server-side events are helpful for understanding
causes of a funnel drop-off which are external to the client-side (for example, payment processing error).

**Note**: Sending server-side events impacts billing. Review the [pricing page](https://www.datadoghq.com/pricing/?product=product-analytics#products)
and contact your Customer Success Manager for more information.

Auto-generated tag Rum Audience Management

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-product-analytics
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_product_analytics.v2.api.product_analytics_api import ProductAnalyticsApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = ProductAnalyticsApi(api_client)
    response = api_instance.submit_product_analytics_event()  # parameters
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
