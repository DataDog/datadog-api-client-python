"""
Order RUM retention filters returns "Ordered" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.rum_retention_filters_api import RUMRetentionFiltersApi
from datadog_api_client.v2.model.rum_retention_filter_type import RUMRetentionFilterType
from datadog_api_client.v2.model.rum_retention_filters_order_data import RUMRetentionFiltersOrderData
from datadog_api_client.v2.model.rum_retention_filters_order_request import RUMRetentionFiltersOrderRequest
from uuid import UUID

# there is a valid "rum_retention_filter" in the system
RUM_RETENTION_FILTER_DATA_ID = environ["RUM_RETENTION_FILTER_DATA_ID"]

body = RUMRetentionFiltersOrderRequest(
    data=[
        RUMRetentionFiltersOrderData(
            type=RUMRetentionFilterType.RETENTION_FILTERS,
            id="default_sessions",
        ),
        RUMRetentionFiltersOrderData(
            type=RUMRetentionFilterType.RETENTION_FILTERS,
            id=RUM_RETENTION_FILTER_DATA_ID,
        ),
        RUMRetentionFiltersOrderData(
            type=RUMRetentionFilterType.RETENTION_FILTERS,
            id="default_errors",
        ),
    ],
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = RUMRetentionFiltersApi(api_client)
    response = api_instance.order_retention_filters(app_id=UUID("15941ba1-e256-4701-9443-96c824b13e88"), body=body)

    print(response)
