"""
Update a tag aggregation rule returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.model.metric_tag_aggregation_rule_type import MetricTagAggregationRuleType
from datadog_api_client.v2.model.metric_tag_aggregation_rule_update_attributes import (
    MetricTagAggregationRuleUpdateAttributes,
)
from datadog_api_client.v2.model.metric_tag_aggregation_rule_update_data import MetricTagAggregationRuleUpdateData
from datadog_api_client.v2.model.metric_tag_aggregation_rule_update_request import MetricTagAggregationRuleUpdateRequest

body = MetricTagAggregationRuleUpdateRequest(
    data=MetricTagAggregationRuleUpdateData(
        type=MetricTagAggregationRuleType.METRIC_TAG_AGGREGATION_RULES,
        id="abc",
        attributes=MetricTagAggregationRuleUpdateAttributes(
            rule_name="my-rule",
            metrics_to_add=[
                "my.metric",
            ],
            metrics_to_remove=[
                "my.other.metric",
            ],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_tag_aggregation_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = MetricsApi(api_client)
    response = api_instance.update_tag_aggregation_rule(id="id", body=body)

    print(response)
