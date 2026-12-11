# Multi-Organization

Distribution `datadog-api-client-multi-org`, imported as `datadog_api_client_multi_org`.

## Description

Organization groups, memberships, policies, and connections between organizations.

Manage connections between organizations. Org connections allow for controlled sharing of data between different Datadog organizations. See the [Cross-Organization Visibiltiy](https://docs.datadoghq.com/account_management/org_settings/cross_org_visibility/) page for more information.

Manage organization groups, memberships, policies, policy overrides, and policy configurations.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-multi-org
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_multi_org.v2.api.org_connections_api import OrgConnectionsApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = OrgConnectionsApi(api_client)
    response = api_instance.list_org_connections()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
