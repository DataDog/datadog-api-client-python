# Storage Management

Distribution `datadog-api-client-storage-management`, imported as `datadog_api_client_storage_management`.

## Description

Storage inventory sync configurations.

Enable Storage Management for S3 buckets, GCS buckets, and Azure containers. Each configuration registers the destination that holds inventory reports for the storage being monitored.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-storage-management
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_storage_management.v2.api.storage_management_api import StorageManagementApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = StorageManagementApi(api_client)
    response = api_instance.upsert_sync_config()  # parameters
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
