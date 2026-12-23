"""
Create an Agent filtering rule returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_filtering_api import MetricsFilteringApi
from datadog_api_client.v2.model.metric_agent_filtering_entry_input import MetricAgentFilteringEntryInput
from datadog_api_client.v2.model.metric_agent_filtering_entry_type import MetricAgentFilteringEntryType
from datadog_api_client.v2.model.metric_agent_filtering_rule_create_attributes import (
    MetricAgentFilteringRuleCreateAttributes,
)
from datadog_api_client.v2.model.metric_agent_filtering_rule_create_data import MetricAgentFilteringRuleCreateData
from datadog_api_client.v2.model.metric_agent_filtering_rule_create_request import MetricAgentFilteringRuleCreateRequest
from datadog_api_client.v2.model.metric_agent_filtering_rule_type import MetricAgentFilteringRuleType

body = MetricAgentFilteringRuleCreateRequest(
    data=MetricAgentFilteringRuleCreateData(
        type=MetricAgentFilteringRuleType.METRIC_AGENT_FILTERING_RULES,
        attributes=MetricAgentFilteringRuleCreateAttributes(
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
configuration.unstable_operations["create_agent_filtering_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = MetricsFilteringApi(api_client)
    response = api_instance.create_agent_filtering_rule(body=body)

    print(response)
