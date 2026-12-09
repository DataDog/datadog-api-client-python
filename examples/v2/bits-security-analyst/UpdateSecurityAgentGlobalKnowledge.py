"""
Update global knowledge returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_global_knowledge_type import SecurityAgentGlobalKnowledgeType
from datadog_api_client.v2.model.security_agent_global_knowledge_update_attributes import (
    SecurityAgentGlobalKnowledgeUpdateAttributes,
)
from datadog_api_client.v2.model.security_agent_global_knowledge_update_data import (
    SecurityAgentGlobalKnowledgeUpdateData,
)
from datadog_api_client.v2.model.security_agent_global_knowledge_update_request import (
    SecurityAgentGlobalKnowledgeUpdateRequest,
)

body = SecurityAgentGlobalKnowledgeUpdateRequest(
    data=SecurityAgentGlobalKnowledgeUpdateData(
        attributes=SecurityAgentGlobalKnowledgeUpdateAttributes(
            content="Corporate VPN egress IPs are 198.51.100.0/24.",
        ),
        type=SecurityAgentGlobalKnowledgeType.GLOBAL_KNOWLEDGE,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_security_agent_global_knowledge"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_global_knowledge(body=body)

    print(response)
