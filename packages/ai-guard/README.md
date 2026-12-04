# AI Guard

Distribution `datadog-api-client-ai-guard`, imported as `datadog_api_client_ai_guard`.

## Description

Evaluation of LLM interactions for prompt injection, jailbreaks and other threats.

Evaluate LLM interactions for security threats such as prompt injection and jailbreak attempts.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-ai-guard
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_ai_guard.v2.api.ai_guard_api import AIGuardApi

configuration = Configuration()
configuration.unstable_operations["evaluate_ai_guard_request"] = True
with ApiClient(configuration) as api_client:
    api_instance = AIGuardApi(api_client)
    response = api_instance.evaluate_ai_guard_request()  # parameters
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
