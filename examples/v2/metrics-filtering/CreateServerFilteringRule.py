"""
Create a Server filtering rule returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_filtering_api import MetricsFilteringApi
from datadog_api_client.v2.model.metric_server_filtering_entry_input import MetricServerFilteringEntryInput
from datadog_api_client.v2.model.metric_server_filtering_entry_type import MetricServerFilteringEntryType
from datadog_api_client.v2.model.metric_server_filtering_rule_create_attributes import (
    MetricServerFilteringRuleCreateAttributes,
)
from datadog_api_client.v2.model.metric_server_filtering_rule_create_data import MetricServerFilteringRuleCreateData
from datadog_api_client.v2.model.metric_server_filtering_rule_create_request import (
    MetricServerFilteringRuleCreateRequest,
)
from datadog_api_client.v2.model.metric_server_filtering_rule_type import MetricServerFilteringRuleType

body = MetricServerFilteringRuleCreateRequest(
    data=MetricServerFilteringRuleCreateData(
        type=MetricServerFilteringRuleType.METRIC_SERVER_FILTERING_RULES,
        attributes=MetricServerFilteringRuleCreateAttributes(
            name="my-rule",
            entries=[
                MetricServerFilteringEntryInput(
                    type=MetricServerFilteringEntryType.METRIC_SERVER_FILTERING_PREFIXES,
                    value="myapp.",
                ),
            ],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_server_filtering_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = MetricsFilteringApi(api_client)
    response = api_instance.create_server_filtering_rule(body=body)

    print(response)
