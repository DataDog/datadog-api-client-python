# AI Gateway

Distribution `datadog-api-client-ai-gateway`, imported as `datadog_api_client_ai_gateway`.

## Description

AI Gateway providers, routing, access, budgets, rate limits and data capture.

AI Gateway routes your applications' LLM requests to the model providers you connect, and
applies your organization's routing, access, spending, rate limit, and data capture rules.

These endpoints allow you to configure:

- Providers: the model providers your organization connects, and the models and pricing each offers.
- Routing rules: the named routes your applications call, and the models that serve each one.
- Access: inbound routing policies and model groups that decide who can use which models.
- Budgets and rate limits: spending caps and request limits, and their current usage.
- Data capture and governance: what request data is recorded, and organization-wide controls.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-ai-gateway
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_ai_gateway.v2.api.ai_gateway_api import AIGatewayApi

configuration = Configuration()
configuration.unstable_operations["list_ai_gateway_budgets"] = True
with ApiClient(configuration) as api_client:
    api_instance = AIGatewayApi(api_client)
    response = api_instance.list_ai_gateway_budgets()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
