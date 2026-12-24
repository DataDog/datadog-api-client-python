"""
Start a logs patterns query returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.logs_api import LogsApi
from datadog_api_client.v2.model.logs_patterns_query_options import LogsPatternsQueryOptions
from datadog_api_client.v2.model.logs_patterns_query_request import LogsPatternsQueryRequest
from datadog_api_client.v2.model.logs_patterns_query_request_attributes import LogsPatternsQueryRequestAttributes
from datadog_api_client.v2.model.logs_patterns_query_request_data import LogsPatternsQueryRequestData
from datadog_api_client.v2.model.logs_patterns_query_type import LogsPatternsQueryType
from datadog_api_client.v2.model.logs_query_filter import LogsQueryFilter
from datadog_api_client.v2.model.logs_storage_tier import LogsStorageTier

body = LogsPatternsQueryRequest(
    data=LogsPatternsQueryRequestData(
        type=LogsPatternsQueryType.LOGS_PATTERNS_QUERY,
        attributes=LogsPatternsQueryRequestAttributes(
            filter=LogsQueryFilter(
                query="service:web-api AND @http.status_code:[200 TO 299]",
                indexes=[
                    "main",
                    "web",
                ],
                _from="now-15m",
                to="now",
                storage_tier=LogsStorageTier.INDEXES,
            ),
            pattern_field="message",
            group_by=[
                "service",
                "status",
            ],
            options=LogsPatternsQueryOptions(
                sample_size=10000,
                samples_per_pattern=5,
                time_buckets=10,
                scaled=True,
                ignore_empty_values=True,
                timezone="UTC",
            ),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_logs_patterns_query"] = True
with ApiClient(configuration) as api_client:
    api_instance = LogsApi(api_client)
    response = api_instance.create_logs_patterns_query(body=body)

    print(response)
