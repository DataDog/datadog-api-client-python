# Agent Observability

Distribution `datadog-api-client-ai-observability`, imported as `datadog_api_client_ai_observability`.

## Description

LLM and agent observability and Model Lab experiment tracking.

Manage Agent Observability spans, data, projects, datasets, dataset records, experiments, prompts, and annotations.

Manage Model Lab projects, runs, artifacts, and facets for ML experiment tracking.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-ai-observability
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_ai_observability.v2.api.agent_observability_api import AgentObservabilityApi

configuration = Configuration()
configuration.unstable_operations["list_llm_obs_custom_eval_configs"] = True
with ApiClient(configuration) as api_client:
    api_instance = AgentObservabilityApi(api_client)
    response = api_instance.list_llm_obs_custom_eval_configs()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
