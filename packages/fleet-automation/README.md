# Fleet Automation

Distribution `datadog-api-client-fleet-automation`, imported as `datadog_api_client_fleet_automation`.

## Description

Agent configuration and upgrade deployments, schedules and Agent health issues.

List open Agent Health issues across your organization and get an issue with its available remediation. Issues are reported by node Agents, Cluster Agents, and OpenTelemetry collectors. The meaning of `resource_id` depends on `resource_kind`: hostname for `host`, DaemonSet UID for `deployment` (node Agent), cluster UUID for `cluster`, hostname of the host running the Cluster Agent for `cluster_agent`, or OpenTelemetry collector ID for `otel`.

Manage automated deployments across your fleet of hosts.

Fleet Automation provides two types of deployments:

Configuration Deployments (`/configure`):
- Apply configuration file changes to target hosts
- Support merge-patch operations to update specific configuration fields
- Support delete operations to remove configuration files
- Useful for updating Datadog Agent settings, integration configs, and more

Package Upgrade Deployments (`/upgrade`):
- Upgrade the Datadog Agent to specific versions

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-fleet-automation
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_fleet_automation.v2.api.agent_health_api import AgentHealthApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = AgentHealthApi(api_client)
    response = api_instance.list_agent_health_host_issues()  # parameters
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
