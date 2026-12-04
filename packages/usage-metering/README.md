# Usage and Billing

Distribution `datadog-api-client-usage-metering`, imported as `datadog_api_client_usage_metering`.

## Description

Usage metering, cost attribution, seat assignment and the product SKU catalog.

Look up the Datadog SKUs that are generally available, together with the public list
prices, allotments, and tiered pricing that apply to them on a given date.

The seats API allows you to view, assign, and unassign seats for your organization.

The usage metering API allows you to get hourly, daily, and
monthly usage across multiple facets of Datadog.
This API is available to all Pro and Enterprise customers.

**Note**: Usage data is delayed by up to 72 hours from when it was incurred.
It is retained for 15 months.

You can retrieve up to 24 hours of hourly usage data for multiple organizations,
and up to two months of hourly usage data for a single organization in one request.
Learn more on the [usage details documentation](https://docs.datadoghq.com/account_management/billing/usage_details/).

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-usage-metering
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_usage_metering.v2.api.product_catalog_api import ProductCatalogApi

configuration = Configuration()
configuration.unstable_operations["list_product_catalog_sk_us"] = True
with ApiClient(configuration) as api_client:
    api_instance = ProductCatalogApi(api_client)
    response = api_instance.list_product_catalog_sk_us()  # parameters
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
