# Governance

Distribution `datadog-api-client-governance`, imported as `datadog_api_client_governance`.

## Description

Audit Trail events, high availability multi-region connections, Governance Console, tag rules and data deletion requests.

Search your Audit Logs events over HTTP.

The Data Deletion API allows the user to target and delete data from the allowed products. It's enabled for Logs and depends on the `logs_delete_data` permission.

The Governance Console finds issues that build up across a Datadog organization over time,
such as API keys nobody uses, users who no longer need access, or custom metrics that are
never queried, and tracks them through to a fix.

These endpoints allow you to:

- Read insights: measures of how your organization uses Datadog, each with the query behind it.
- Configure controls: the rules deciding how one kind of issue is found and what is done about it.
- Act on detections: the issues a control found. Assign, defer, accept as an exception, or fix.
- Manage settings: organization-wide configuration and notification destinations.

See the [Governance Console page](https://docs.datadoghq.com/account_management/governance_console/)
for more information.

Configure High Availability Multi-Region (HAMR) connections between Datadog organizations.
HAMR provides disaster recovery capabilities by maintaining synchronized data between primary
and secondary organizations across different datacenters.

Tag Rules define rules that govern which tag values are accepted for a given tag key,
scoped to a particular telemetry source (such as logs, spans, or metrics). Rules can be
`blocking` (data not matching the rule is rejected) or `surfacing` (matching data is
highlighted but not blocked). Each rule reports a compliance `score` derived from how
much recent telemetry adheres to the rule. RUM supports only `surfacing` rules.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-governance
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_governance.v2.api.audit_api import AuditApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = AuditApi(api_client)
    response = api_instance.list_audit_logs()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
