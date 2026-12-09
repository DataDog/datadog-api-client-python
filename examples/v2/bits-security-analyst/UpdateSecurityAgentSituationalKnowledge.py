"""
Update situational knowledge returns "OK" response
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
from datetime import datetime
from dateutil.tz import tzutc

body = SecurityAgentSituationalKnowledgeUpdateRequest(
    data=SecurityAgentSituationalKnowledgeUpdateData(
        attributes=SecurityAgentSituationalKnowledgeUpdateAttributes(
            applicable_datasource="aws_cloudtrail",
            content="Security team is running an authorized scan from 203.0.113.10 through next Monday.",
            expected_version=1,
            expires_at=datetime(2026, 12, 31, 23, 59, 59, tzinfo=tzutc()),
            status=SecurityAgentSituationalKnowledgeStatus.ENABLED,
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
configuration.unstable_operations["update_security_agent_situational_knowledge"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_situational_knowledge(knowledge_id="knowledge_id", body=body)

    print(response)
