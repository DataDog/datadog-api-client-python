# Deployment Gates

Distribution `datadog-api-client-deployment-gates`, imported as `datadog_api_client_deployment_gates`.

## Description

Deployment gates and their rules and evaluations.

Manage Deployment Gates using this API to reduce the likelihood and impact of incidents caused by deployments. See the [Deployment Gates documentation](https://docs.datadoghq.com/deployment_gates/) for more information.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-deployment-gates
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_deployment_gates.v2.api.deployment_gates_api import DeploymentGatesApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = DeploymentGatesApi(api_client)
    response = api_instance.list_deployment_gates()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
