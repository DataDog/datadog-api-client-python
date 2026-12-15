# Bits AI

Distribution `datadog-api-client-bits-ai`, imported as `datadog_api_client_bits_ai`.

## Description

Bits AI SRE investigations, and Bits Security Analyst investigations of Cloud SIEM signals.

Use the Bits AI endpoints to retrieve AI-powered investigations.

Use the Bits Security Analyst endpoints to start investigations of your Cloud SIEM signals, find their
investigations, read an investigation's verdict and findings, and count investigations.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-bits-ai
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_bits_ai.v2.api.bits_ai_api import BitsAIApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = BitsAIApi(api_client)
    response = api_instance.list_investigations()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
