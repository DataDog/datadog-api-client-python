# App and API Protection

Distribution `datadog-api-client-app-api-protection`, imported as `datadog_api_client_app_api_protection`.

## Description

App and API Protection WAF rules, exclusion filters and policies.

[Datadog Application Security](https://docs.datadoghq.com/security/application_security/) provides protection against
application-level attacks that aim to exploit code-level vulnerabilities,
such as Server-Side-Request-Forgery (SSRF), SQL injection, Log4Shell, and
Reflected Cross-Site-Scripting (XSS). You can monitor and protect apps
hosted directly on a server, Docker, Kubernetes, Amazon ECS, and (for
supported languages) AWS Fargate.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-app-api-protection
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_app_api_protection.v2.api.application_security_api import ApplicationSecurityApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = ApplicationSecurityApi(api_client)
    response = api_instance.list_application_security_waf_custom_rules()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
