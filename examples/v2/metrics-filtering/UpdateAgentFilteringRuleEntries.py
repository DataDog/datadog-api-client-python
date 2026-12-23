"""
Replace an Agent filtering rule returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_filtering_api import MetricsFilteringApi
from datadog_api_client.v2.model.metric_agent_filtering_entry_input import MetricAgentFilteringEntryInput
from datadog_api_client.v2.model.metric_agent_filtering_entry_type import MetricAgentFilteringEntryType
from datadog_api_client.v2.model.metric_agent_filtering_rule_replace_attributes import (
    MetricAgentFilteringRuleReplaceAttributes,
)
from datadog_api_client.v2.model.metric_agent_filtering_rule_replace_data import MetricAgentFilteringRuleReplaceData
from datadog_api_client.v2.model.metric_agent_filtering_rule_replace_request import (
    MetricAgentFilteringRuleReplaceRequest,
)
from datadog_api_client.v2.model.metric_agent_filtering_rule_type import MetricAgentFilteringRuleType

body = MetricAgentFilteringRuleReplaceRequest(
    data=MetricAgentFilteringRuleReplaceData(
        type=MetricAgentFilteringRuleType.METRIC_AGENT_FILTERING_RULES,
        id="abc",
        attributes=MetricAgentFilteringRuleReplaceAttributes(
            name="my-rule",
            entries=[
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
configuration.unstable_operations["update_agent_filtering_rule_entries"] = True
with ApiClient(configuration) as api_client:
    api_instance = MetricsFilteringApi(api_client)
    response = api_instance.update_agent_filtering_rule_entries(id="id", body=body)

    print(response)
