"""
Replace a Server filtering rule returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_filtering_api import MetricsFilteringApi
from datadog_api_client.v2.model.metric_server_filtering_entry_input import MetricServerFilteringEntryInput
from datadog_api_client.v2.model.metric_server_filtering_entry_type import MetricServerFilteringEntryType
from datadog_api_client.v2.model.metric_server_filtering_rule_replace_attributes import (
    MetricServerFilteringRuleReplaceAttributes,
)
from datadog_api_client.v2.model.metric_server_filtering_rule_replace_data import MetricServerFilteringRuleReplaceData
from datadog_api_client.v2.model.metric_server_filtering_rule_replace_request import (
    MetricServerFilteringRuleReplaceRequest,
)
from datadog_api_client.v2.model.metric_server_filtering_rule_type import MetricServerFilteringRuleType

body = MetricServerFilteringRuleReplaceRequest(
    data=MetricServerFilteringRuleReplaceData(
        type=MetricServerFilteringRuleType.METRIC_SERVER_FILTERING_RULES,
        id="550e8400-e29b-41d4-a716-446655440000",
        attributes=MetricServerFilteringRuleReplaceAttributes(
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
configuration.unstable_operations["update_server_filtering_rule_entries"] = True
with ApiClient(configuration) as api_client:
    api_instance = MetricsFilteringApi(api_client)
    response = api_instance.update_server_filtering_rule_entries(id="id", body=body)

    print(response)
