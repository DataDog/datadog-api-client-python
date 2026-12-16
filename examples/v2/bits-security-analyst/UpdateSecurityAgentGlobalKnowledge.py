"""
Update the global knowledge returns "OK" response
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
        type=SecurityAgentGlobalKnowledgeType.GLOBAL_KNOWLEDGE,
        attributes=SecurityAgentGlobalKnowledgeUpdateAttributes(
            content="Our production AWS accounts are 123456789012 and 210987654321.",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_security_agent_global_knowledge"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_global_knowledge(body=body)

    print(response)
