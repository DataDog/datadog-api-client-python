"""
Create a procedural knowledge entry returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_procedural_knowledge_create_attributes import (
    SecurityAgentProceduralKnowledgeCreateAttributes,
)
from datadog_api_client.v2.model.security_agent_procedural_knowledge_create_data import (
    SecurityAgentProceduralKnowledgeCreateData,
)
from datadog_api_client.v2.model.security_agent_procedural_knowledge_create_request import (
    SecurityAgentProceduralKnowledgeCreateRequest,
)
from datadog_api_client.v2.model.security_agent_procedural_knowledge_status import (
    SecurityAgentProceduralKnowledgeStatus,
)
from datadog_api_client.v2.model.security_agent_procedural_knowledge_type import SecurityAgentProceduralKnowledgeType

body = SecurityAgentProceduralKnowledgeCreateRequest(
    data=SecurityAgentProceduralKnowledgeCreateData(
        type=SecurityAgentProceduralKnowledgeType.PROCEDURAL_KNOWLEDGE,
        attributes=SecurityAgentProceduralKnowledgeCreateAttributes(
            name="Example-Bits-Security-Analyst",
            content="1. Check the user's recent VPN logins.\n2. Ask the user to confirm the login. Example-Bits-Security-Analyst",
            tags=[
                "source:okta",
            ],
            status=SecurityAgentProceduralKnowledgeStatus.DISABLED,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_security_agent_procedural_knowledge"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.create_security_agent_procedural_knowledge(body=body)

    print(response)
