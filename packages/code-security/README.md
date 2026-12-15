# Code Security

Distribution `datadog-api-client-code-security`, imported as `datadog_api_client_code_security`.

## Description

Static analysis rulesets and analysis server.

Manage the configuration of Code Security, such as custom IaC (Infrastructure as Code) rules written in Rego.
See [Code Security](https://docs.datadoghq.com/security/code_security/) for more information.

API for static analysis

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-code-security
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_code_security.v2.api.code_security_api import CodeSecurityApi

configuration = Configuration()
configuration.unstable_operations["list_security_ia_c_custom_rules"] = True
with ApiClient(configuration) as api_client:
    api_instance = CodeSecurityApi(api_client)
    response = api_instance.list_security_ia_c_custom_rules()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
