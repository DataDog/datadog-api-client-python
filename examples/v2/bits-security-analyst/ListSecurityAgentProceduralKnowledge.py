"""
List procedural knowledge returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_procedural_knowledge_status import (
    SecurityAgentProceduralKnowledgeStatus,
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_security_agent_procedural_knowledge"] = True
configuration.unstable_operations["list_security_agent_procedural_knowledge"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.list_security_agent_procedural_knowledge(
        filter_status=SecurityAgentProceduralKnowledgeStatus.DISABLED,
        page_size=50,
    )

    print(response)
