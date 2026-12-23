"""
Update a Bits Security Analyst detection rule returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_detection_rule_type import SecurityAgentDetectionRuleType
from datadog_api_client.v2.model.security_agent_detection_rule_update_attributes import (
    SecurityAgentDetectionRuleUpdateAttributes,
)
from datadog_api_client.v2.model.security_agent_detection_rule_update_data import SecurityAgentDetectionRuleUpdateData
from datadog_api_client.v2.model.security_agent_detection_rule_update_request import (
    SecurityAgentDetectionRuleUpdateRequest,
)

# there is a valid "security_rule" in the system
SECURITY_RULE_ID = environ["SECURITY_RULE_ID"]

body = SecurityAgentDetectionRuleUpdateRequest(
    data=SecurityAgentDetectionRuleUpdateData(
        id=SECURITY_RULE_ID,
        type=SecurityAgentDetectionRuleType.SECURITY_AGENT_DETECTION_RULE,
        attributes=SecurityAgentDetectionRuleUpdateAttributes(
            enabled=False,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_detection_rule(rule_id=SECURITY_RULE_ID, body=body)

    print(response)
