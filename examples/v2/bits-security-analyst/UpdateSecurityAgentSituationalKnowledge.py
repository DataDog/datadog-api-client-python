"""
Update a situational knowledge entry returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
    SecurityAgentSituationalKnowledgeStatus,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_type import SecurityAgentSituationalKnowledgeType
from datadog_api_client.v2.model.security_agent_situational_knowledge_update_attributes import (
    SecurityAgentSituationalKnowledgeUpdateAttributes,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_update_data import (
    SecurityAgentSituationalKnowledgeUpdateData,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_update_request import (
    SecurityAgentSituationalKnowledgeUpdateRequest,
)

# there is a valid "situational_knowledge" in the system
SITUATIONAL_KNOWLEDGE_DATA_ID = environ["SITUATIONAL_KNOWLEDGE_DATA_ID"]

body = SecurityAgentSituationalKnowledgeUpdateRequest(
    data=SecurityAgentSituationalKnowledgeUpdateData(
        id=SITUATIONAL_KNOWLEDGE_DATA_ID,
        type=SecurityAgentSituationalKnowledgeType.SITUATIONAL_KNOWLEDGE,
        attributes=SecurityAgentSituationalKnowledgeUpdateAttributes(
            title="Example-Bits-Security-Analyst",
            content="Large S3 reads from role backup-runner between 01:00 and 04:00 UTC are expected. Example-Bits-Security-Analyst",
            tags=[
                "service:backup",
            ],
            status=SecurityAgentSituationalKnowledgeStatus.DISABLED,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_security_agent_situational_knowledge"] = True
configuration.unstable_operations["update_security_agent_situational_knowledge"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_situational_knowledge(
        knowledge_id=SITUATIONAL_KNOWLEDGE_DATA_ID, body=body
    )

    print(response)
