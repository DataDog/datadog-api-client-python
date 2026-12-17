"""
List RUM retention filter suggestions returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.rum_retention_filters_api import RUMRetentionFiltersApi
from uuid import UUID

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = RUMRetentionFiltersApi(api_client)
    response = api_instance.list_rum_retention_filter_suggestions(
        app_id=UUID("49651cb8-64f0-4673-abab-83a61caf5ab0"),
    )

    print(response)
