"""
Search cost recommendations returns "OK" response with pagination
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.cloud_cost_management_api import CloudCostManagementApi
from datadog_api_client.v2.model.recommendations_filter_request import RecommendationsFilterRequest
from datadog_api_client.v2.model.recommendations_filter_request_data import RecommendationsFilterRequestData
from datadog_api_client.v2.model.recommendations_filter_request_data_attributes import (
    RecommendationsFilterRequestDataAttributes,
)
from datadog_api_client.v2.model.recommendations_filter_request_data_type import RecommendationsFilterRequestDataType
from datadog_api_client.v2.model.recommendations_filter_request_scope import RecommendationsFilterRequestScope
from datadog_api_client.v2.model.recommendations_filter_request_sort_items import RecommendationsFilterRequestSortItems

body = RecommendationsFilterRequest(
    data=RecommendationsFilterRequestData(
        attributes=RecommendationsFilterRequestDataAttributes(
            projection=[
                "@recommender.id",
                "env",
            ],
            scope=RecommendationsFilterRequestScope.CCM,
            sort=[
                RecommendationsFilterRequestSortItems(
                    expression="@potential_daily_savings",
                    order="DESC",
                ),
            ],
        ),
        id="@resource_table:aws_ec2_instance",
        type=RecommendationsFilterRequestDataType.RECOMMENDATIONS_FILTER,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["search_cost_recommendations"] = True
with ApiClient(configuration) as api_client:
    api_instance = CloudCostManagementApi(api_client)
    items = api_instance.search_cost_recommendations_with_pagination(body=body)
    for item in items:
        print(item)
