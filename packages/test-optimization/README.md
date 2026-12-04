# Test Optimization

Distribution `datadog-api-client-test-optimization`, imported as `datadog_api_client_test_optimization`.

## Description

Test events, Test Optimization settings and code coverage summaries.

Search or aggregate your CI Visibility test events over HTTP. See the [Test Visibility in Datadog page](https://docs.datadoghq.com/tests/) for more information.

Retrieve and analyze code coverage data from Code Coverage. See the [Code Coverage page](https://docs.datadoghq.com/code_coverage/) for more information.

Search and manage flaky tests through Test Optimization. See the [Test Optimization page](https://docs.datadoghq.com/tests/) for more information.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-test-optimization
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_test_optimization.v2.api.ci_visibility_tests_api import CIVisibilityTestsApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = CIVisibilityTestsApi(api_client)
    response = api_instance.aggregate_ci_app_test_events()  # parameters
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
