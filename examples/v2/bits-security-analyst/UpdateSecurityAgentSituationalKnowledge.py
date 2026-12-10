"""
Update a situational knowledge entry returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_situational_knowledge_non_deleted_status import (
    SecurityAgentSituationalKnowledgeNonDeletedStatus,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_request import (
    SecurityAgentSituationalKnowledgeRequest,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_request_attributes import (
    SecurityAgentSituationalKnowledgeRequestAttributes,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_request_data import (
    SecurityAgentSituationalKnowledgeRequestData,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_type import SecurityAgentSituationalKnowledgeType
from datetime import datetime
from dateutil.tz import tzutc

body = SecurityAgentSituationalKnowledgeRequest(
    data=SecurityAgentSituationalKnowledgeRequestData(
        attributes=SecurityAgentSituationalKnowledgeRequestAttributes(
            applicable_datasource="cloudtrail",
            approve=False,
            content="The backup-runner service account logs in from 10.0.0.0/8 every night at 02:00 UTC.",
            expected_version=2,
            expiration_time=datetime(2027, 1, 1, 0, 0, tzinfo=tzutc()),
            knowledge_source_id="run-42",
            status=SecurityAgentSituationalKnowledgeNonDeletedStatus.ENABLED,
            tags=[
                "service:backup-runner",
            ],
            title="Nightly backup job",
        ),
        type=SecurityAgentSituationalKnowledgeType.BITS_AI_ANALYST_SITUATIONAL_KNOWLEDGE,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_security_agent_situational_knowledge"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_situational_knowledge(knowledge_id="knowledge_id", body=body)

    print(response)
