"""
Aggregate cost recommendations returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.cloud_cost_management_api import CloudCostManagementApi
from datadog_api_client.v2.model.query_sort_order import QuerySortOrder
from datadog_api_client.v2.model.recommendations_aggregate_compute import RecommendationsAggregateCompute
from datadog_api_client.v2.model.recommendations_aggregate_function import RecommendationsAggregateFunction
from datadog_api_client.v2.model.recommendations_aggregate_group_by import RecommendationsAggregateGroupBy
from datadog_api_client.v2.model.recommendations_aggregate_request import RecommendationsAggregateRequest
from datadog_api_client.v2.model.recommendations_aggregate_request_attributes import (
    RecommendationsAggregateRequestAttributes,
)
from datadog_api_client.v2.model.recommendations_aggregate_request_data import RecommendationsAggregateRequestData
from datadog_api_client.v2.model.recommendations_aggregate_request_data_type import (
    RecommendationsAggregateRequestDataType,
)
from datadog_api_client.v2.model.recommendations_aggregate_sort import RecommendationsAggregateSort
from datadog_api_client.v2.model.recommendations_aggregate_sort_type import RecommendationsAggregateSortType

body = RecommendationsAggregateRequest(
    data=RecommendationsAggregateRequestData(
        attributes=RecommendationsAggregateRequestAttributes(
            computes=[
                RecommendationsAggregateCompute(
                    aggregation=RecommendationsAggregateFunction.SUM,
                    expression="@potential_daily_savings",
                    output="savings",
                ),
                RecommendationsAggregateCompute(
                    aggregation=RecommendationsAggregateFunction.COUNT,
                    output="recs",
                ),
            ],
            filter="@status:Open",
            group_by=[
                RecommendationsAggregateGroupBy(
                    expression="@cloud_provider",
                    limit=5,
                    sort=RecommendationsAggregateSort(
                        aggregation=RecommendationsAggregateFunction.SUM,
                        expression="@potential_daily_savings",
                        order=QuerySortOrder.DESC,
                        type=RecommendationsAggregateSortType.MEASURE,
                    ),
                ),
                RecommendationsAggregateGroupBy(
                    expression="@resource_type",
                    limit=20,
                    sort=RecommendationsAggregateSort(
                        aggregation=RecommendationsAggregateFunction.SUM,
                        expression="@potential_daily_savings",
                        order=QuerySortOrder.DESC,
                        type=RecommendationsAggregateSortType.MEASURE,
                    ),
                ),
            ],
        ),
        type=RecommendationsAggregateRequestDataType.RECOMMENDATIONS_AGGREGATE_REQUEST,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["aggregate_cost_recommendations"] = True
with ApiClient(configuration) as api_client:
    api_instance = CloudCostManagementApi(api_client)
    response = api_instance.aggregate_cost_recommendations(body=body)

    print(response)
