"""
Create a situational knowledge entry returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_situational_knowledge_create_attributes import (
    SecurityAgentSituationalKnowledgeCreateAttributes,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_create_data import (
    SecurityAgentSituationalKnowledgeCreateData,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_create_request import (
    SecurityAgentSituationalKnowledgeCreateRequest,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
    SecurityAgentSituationalKnowledgeStatus,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_type import SecurityAgentSituationalKnowledgeType

body = SecurityAgentSituationalKnowledgeCreateRequest(
    data=SecurityAgentSituationalKnowledgeCreateData(
        type=SecurityAgentSituationalKnowledgeType.SITUATIONAL_KNOWLEDGE,
        attributes=SecurityAgentSituationalKnowledgeCreateAttributes(
            title="Example-Bits-Security-Analyst",
            content="Large S3 reads from role backup-runner between 01:00 and 03:00 UTC are expected. Example-Bits-Security-Analyst",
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
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.create_security_agent_situational_knowledge(body=body)

    print(response)
