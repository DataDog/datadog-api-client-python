# Security Findings

Distribution `datadog-api-client-security-findings`, imported as `datadog_api_client_security_findings`.

## Description

Findings, triage, findings automation rules, vulnerabilities and SBOMs.

Search and triage security findings, create cases and tickets for them, and manage automation rules.

List vulnerabilities and vulnerable assets, get SBOMs, and import vulnerabilities from third-party scanners.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-security-findings
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_security_findings.v2.api.security_findings_api import SecurityFindingsApi

configuration = Configuration()
configuration.unstable_operations["list_findings"] = True
with ApiClient(configuration) as api_client:
    api_instance = SecurityFindingsApi(api_client)
    response = api_instance.list_findings()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
