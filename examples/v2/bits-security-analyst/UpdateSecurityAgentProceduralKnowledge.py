"""
Update a procedural knowledge entry returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_procedural_knowledge_request import (
    SecurityAgentProceduralKnowledgeRequest,
)
from datadog_api_client.v2.model.security_agent_procedural_knowledge_request_attributes import (
    SecurityAgentProceduralKnowledgeRequestAttributes,
)
from datadog_api_client.v2.model.security_agent_procedural_knowledge_request_data import (
    SecurityAgentProceduralKnowledgeRequestData,
)
from datadog_api_client.v2.model.security_agent_procedural_knowledge_status import (
    SecurityAgentProceduralKnowledgeStatus,
)
from datadog_api_client.v2.model.security_agent_procedural_knowledge_type import SecurityAgentProceduralKnowledgeType

body = SecurityAgentProceduralKnowledgeRequest(
    data=SecurityAgentProceduralKnowledgeRequestData(
        attributes=SecurityAgentProceduralKnowledgeRequestAttributes(
            content="1. Check the user's recent VPN logins.\n2. Ask the user to confirm the login.",
            name="Triage impossible travel",
            status=SecurityAgentProceduralKnowledgeStatus.ENABLED,
            tags=[
                "source:okta",
            ],
        ),
        type=SecurityAgentProceduralKnowledgeType.BITS_AI_ANALYST_PROCEDURAL_KNOWLEDGE,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_security_agent_procedural_knowledge"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_procedural_knowledge(knowledge_id="knowledge_id", body=body)

    print(response)
