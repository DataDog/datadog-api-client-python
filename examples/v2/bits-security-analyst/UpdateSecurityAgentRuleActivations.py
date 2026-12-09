"""
Bulk update detection rule activations returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_rule_activation_bulk_item import SecurityAgentRuleActivationBulkItem
from datadog_api_client.v2.model.security_agent_rule_activations_bulk_update_attributes import (
    SecurityAgentRuleActivationsBulkUpdateAttributes,
)
from datadog_api_client.v2.model.security_agent_rule_activations_bulk_update_data import (
    SecurityAgentRuleActivationsBulkUpdateData,
)
from datadog_api_client.v2.model.security_agent_rule_activations_bulk_update_request import (
    SecurityAgentRuleActivationsBulkUpdateRequest,
)
from datadog_api_client.v2.model.security_agent_rule_activations_bulk_update_type import (
    SecurityAgentRuleActivationsBulkUpdateType,
)

body = SecurityAgentRuleActivationsBulkUpdateRequest(
    data=SecurityAgentRuleActivationsBulkUpdateData(
        attributes=SecurityAgentRuleActivationsBulkUpdateAttributes(
            rules=[
                SecurityAgentRuleActivationBulkItem(
                    enabled=True,
                    rule_id="abc-def-ghi",
                ),
            ],
        ),
        type=SecurityAgentRuleActivationsBulkUpdateType.RULE_ACTIVATIONS_BULK_UPDATE,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_security_agent_rule_activations"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_rule_activations(body=body)

    print(response)
