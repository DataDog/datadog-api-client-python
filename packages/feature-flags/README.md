# Feature Flags

Distribution `datadog-api-client-feature-flags`, imported as `datadog_api_client_feature_flags`.

## Description

Feature flags, environments and allocations.

Manage feature flags, environments, and approval suggestions.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-feature-flags
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_feature_flags.v2.api.feature_flags_api import FeatureFlagsApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = FeatureFlagsApi(api_client)
    response = api_instance.list_feature_flags()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
