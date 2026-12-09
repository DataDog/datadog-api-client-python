"""
Set a detection rule activation returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_rule_activation_type import SecurityAgentRuleActivationType
from datadog_api_client.v2.model.security_agent_rule_activation_update_attributes import (
    SecurityAgentRuleActivationUpdateAttributes,
)
from datadog_api_client.v2.model.security_agent_rule_activation_update_data import SecurityAgentRuleActivationUpdateData
from datadog_api_client.v2.model.security_agent_rule_activation_update_request import (
    SecurityAgentRuleActivationUpdateRequest,
)

body = SecurityAgentRuleActivationUpdateRequest(
    data=SecurityAgentRuleActivationUpdateData(
        attributes=SecurityAgentRuleActivationUpdateAttributes(
            enabled=True,
        ),
        type=SecurityAgentRuleActivationType.RULE_ACTIVATION,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_security_agent_rule_activation"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_rule_activation(rule_id="abc-def-ghi", body=body)

    print(response)
