"""
Create situational knowledge returns "Created" response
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
from datadog_api_client.v2.model.security_agent_situational_knowledge_create_status import (
    SecurityAgentSituationalKnowledgeCreateStatus,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_type import SecurityAgentSituationalKnowledgeType
from datetime import datetime
from dateutil.tz import tzutc

body = SecurityAgentSituationalKnowledgeCreateRequest(
    data=SecurityAgentSituationalKnowledgeCreateData(
        attributes=SecurityAgentSituationalKnowledgeCreateAttributes(
            applicable_datasource="aws_cloudtrail",
            content="Security team is running an authorized scan from 203.0.113.10 through Friday.",
            expires_at=datetime(2026, 12, 31, 23, 59, 59, tzinfo=tzutc()),
            status=SecurityAgentSituationalKnowledgeCreateStatus.ENABLED,
            tags=[
                "source:cloudtrail",
            ],
            title="Planned penetration test",
        ),
        type=SecurityAgentSituationalKnowledgeType.SITUATIONAL_KNOWLEDGE,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_security_agent_situational_knowledge"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.create_security_agent_situational_knowledge(body=body)

    print(response)
