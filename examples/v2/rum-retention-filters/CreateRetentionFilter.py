"""
Create a RUM retention filter returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.rum_retention_filters_api import RUMRetentionFiltersApi
from datadog_api_client.v2.model.rum_retention_filter_create_attributes import RUMRetentionFilterCreateAttributes
from datadog_api_client.v2.model.rum_retention_filter_create_data import RUMRetentionFilterCreateData
from datadog_api_client.v2.model.rum_retention_filter_create_request import RUMRetentionFilterCreateRequest
from datadog_api_client.v2.model.rum_retention_filter_event_type import RUMRetentionFilterEventType
from datadog_api_client.v2.model.rum_retention_filter_type import RUMRetentionFilterType
from uuid import UUID

body = RUMRetentionFilterCreateRequest(
    data=RUMRetentionFilterCreateData(
        type=RUMRetentionFilterType.RETENTION_FILTERS,
        attributes=RUMRetentionFilterCreateAttributes(
            name="Test creating retention filter",
            event_type=RUMRetentionFilterEventType.SESSION,
            query="custom_query",
            sample_rate=50.0,
            enabled=True,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = RUMRetentionFiltersApi(api_client)
    response = api_instance.create_retention_filter(app_id=UUID("a33671aa-24fd-4dcd-ba4b-5bbdbafe7690"), body=body)

    print(response)
