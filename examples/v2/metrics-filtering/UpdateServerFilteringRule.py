"""
Update a Server filtering rule returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_filtering_api import MetricsFilteringApi
from datadog_api_client.v2.model.metric_server_filtering_entry_input import MetricServerFilteringEntryInput
from datadog_api_client.v2.model.metric_server_filtering_entry_type import MetricServerFilteringEntryType
from datadog_api_client.v2.model.metric_server_filtering_rule_type import MetricServerFilteringRuleType
from datadog_api_client.v2.model.metric_server_filtering_rule_update_attributes import (
    MetricServerFilteringRuleUpdateAttributes,
)
from datadog_api_client.v2.model.metric_server_filtering_rule_update_data import MetricServerFilteringRuleUpdateData
from datadog_api_client.v2.model.metric_server_filtering_rule_update_request import (
    MetricServerFilteringRuleUpdateRequest,
)

body = MetricServerFilteringRuleUpdateRequest(
    data=MetricServerFilteringRuleUpdateData(
        type=MetricServerFilteringRuleType.METRIC_SERVER_FILTERING_RULES,
        id="550e8400-e29b-41d4-a716-446655440000",
        attributes=MetricServerFilteringRuleUpdateAttributes(
            name="my-rule",
            entries_to_add=[
                MetricServerFilteringEntryInput(
                    type=MetricServerFilteringEntryType.METRIC_SERVER_FILTERING_PREFIXES,
                    value="myapp.",
                ),
            ],
            entries_to_remove=[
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
configuration.unstable_operations["update_server_filtering_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = MetricsFilteringApi(api_client)
    response = api_instance.update_server_filtering_rule(id="id", body=body)

    print(response)
