"""
Get a RUM retention filter returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.rum_retention_filters_api import RUMRetentionFiltersApi
from uuid import UUID

# there is a valid "rum_retention_filter" in the system
RUM_RETENTION_FILTER_DATA_ID = environ["RUM_RETENTION_FILTER_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = RUMRetentionFiltersApi(api_client)
    response = api_instance.get_retention_filter(
        app_id=UUID("15941ba1-e256-4701-9443-96c824b13e88"),
        rf_id=RUM_RETENTION_FILTER_DATA_ID,
    )

    print(response)
