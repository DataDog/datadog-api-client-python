"""
Create a tag aggregation rule returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.model.metric_tag_aggregation_rule_create_attributes import (
    MetricTagAggregationRuleCreateAttributes,
)
from datadog_api_client.v2.model.metric_tag_aggregation_rule_create_data import MetricTagAggregationRuleCreateData
from datadog_api_client.v2.model.metric_tag_aggregation_rule_create_request import MetricTagAggregationRuleCreateRequest
from datadog_api_client.v2.model.metric_tag_aggregation_rule_type import MetricTagAggregationRuleType

body = MetricTagAggregationRuleCreateRequest(
    data=MetricTagAggregationRuleCreateData(
        type=MetricTagAggregationRuleType.METRIC_TAG_AGGREGATION_RULES,
        attributes=MetricTagAggregationRuleCreateAttributes(
            rule_name="my-rule",
            metric_names=[
                "my.metric",
            ],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_tag_aggregation_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = MetricsApi(api_client)
    response = api_instance.create_tag_aggregation_rule(body=body)

    print(response)
