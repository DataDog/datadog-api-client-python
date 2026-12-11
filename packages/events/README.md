# Event Management

Distribution `datadog-api-client-events`, imported as `datadog_api_client_events`.

## Description

Event submission and search.

The Event Management API allows you to programmatically post events to the Events Explorer and fetch events from the Events Explorer. See the [Event Management page](https://docs.datadoghq.com/service_management/events/) for more information.

**Update to Datadog monitor events `aggregation_key` starting March 1, 2025:** The Datadog monitor events `aggregation_key` is unique to each Monitor ID. Starting March 1st, this key will also include Monitor Group, making it unique per *Monitor ID and Monitor Group*. If you're using monitor events `aggregation_key` in dashboard queries or the Event API, you must migrate to use `@monitor.id`. Reach out to [support](https://www.datadoghq.com/support/) if you have any question.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Installation

```sh
pip install datadog-api-client-core datadog-api-client-events
```

## Getting Started

```python
from datadog_api_client_core import ApiClient, Configuration
from datadog_api_client_events.v2.api.events_api import EventsApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = EventsApi(api_client)
    response = api_instance.list_events()
    print(response)
```

See the README of `datadog-api-client-core` for authentication, servers, unstable operations and retries.

## Author

support@datadoghq.com
