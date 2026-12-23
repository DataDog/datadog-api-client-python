"""
Update an Agent filtering rule returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_filtering_api import MetricsFilteringApi
from datadog_api_client.v2.model.metric_agent_filtering_entry_input import MetricAgentFilteringEntryInput
from datadog_api_client.v2.model.metric_agent_filtering_entry_type import MetricAgentFilteringEntryType
from datadog_api_client.v2.model.metric_agent_filtering_rule_type import MetricAgentFilteringRuleType
from datadog_api_client.v2.model.metric_agent_filtering_rule_update_attributes import (
    MetricAgentFilteringRuleUpdateAttributes,
)
from datadog_api_client.v2.model.metric_agent_filtering_rule_update_data import MetricAgentFilteringRuleUpdateData
from datadog_api_client.v2.model.metric_agent_filtering_rule_update_request import MetricAgentFilteringRuleUpdateRequest

body = MetricAgentFilteringRuleUpdateRequest(
    data=MetricAgentFilteringRuleUpdateData(
        type=MetricAgentFilteringRuleType.METRIC_AGENT_FILTERING_RULES,
        id="abc",
        attributes=MetricAgentFilteringRuleUpdateAttributes(
            name="my-rule",
            entries_to_add=[
                MetricAgentFilteringEntryInput(
                    type=MetricAgentFilteringEntryType.METRIC_AGENT_FILTERING_PREFIXES,
                    value="myapp.",
                ),
            ],
            entries_to_remove=[
                MetricAgentFilteringEntryInput(
                    type=MetricAgentFilteringEntryType.METRIC_AGENT_FILTERING_PREFIXES,
                    value="myapp.",
                ),
            ],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_agent_filtering_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = MetricsFilteringApi(api_client)
    response = api_instance.update_agent_filtering_rule(id="id", body=body)

    print(response)
