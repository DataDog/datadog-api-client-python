"""
Update a procedural knowledge entry returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_procedural_knowledge_status import (
    SecurityAgentProceduralKnowledgeStatus,
)
from datadog_api_client.v2.model.security_agent_procedural_knowledge_type import SecurityAgentProceduralKnowledgeType
from datadog_api_client.v2.model.security_agent_procedural_knowledge_update_attributes import (
    SecurityAgentProceduralKnowledgeUpdateAttributes,
)
from datadog_api_client.v2.model.security_agent_procedural_knowledge_update_data import (
    SecurityAgentProceduralKnowledgeUpdateData,
)
from datadog_api_client.v2.model.security_agent_procedural_knowledge_update_request import (
    SecurityAgentProceduralKnowledgeUpdateRequest,
)

# there is a valid "procedural_knowledge" in the system
PROCEDURAL_KNOWLEDGE_DATA_ATTRIBUTES_NAME = environ["PROCEDURAL_KNOWLEDGE_DATA_ATTRIBUTES_NAME"]
PROCEDURAL_KNOWLEDGE_DATA_ID = environ["PROCEDURAL_KNOWLEDGE_DATA_ID"]

body = SecurityAgentProceduralKnowledgeUpdateRequest(
    data=SecurityAgentProceduralKnowledgeUpdateData(
        id=PROCEDURAL_KNOWLEDGE_DATA_ID,
        type=SecurityAgentProceduralKnowledgeType.PROCEDURAL_KNOWLEDGE,
        attributes=SecurityAgentProceduralKnowledgeUpdateAttributes(
            name=PROCEDURAL_KNOWLEDGE_DATA_ATTRIBUTES_NAME,
            content="1. Check the user's recent VPN logins.\n2. Check the device posture.\n3. Ask the user to confirm the login. Example-Bits-Security-Analyst",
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
configuration.unstable_operations["update_security_agent_procedural_knowledge"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_procedural_knowledge(
        knowledge_id=PROCEDURAL_KNOWLEDGE_DATA_ID, body=body
    )

    print(response)
