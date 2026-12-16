"""
Create a skill returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_skill_create_attributes import SecurityAgentSkillCreateAttributes
from datadog_api_client.v2.model.security_agent_skill_create_data import SecurityAgentSkillCreateData
from datadog_api_client.v2.model.security_agent_skill_create_request import SecurityAgentSkillCreateRequest
from datadog_api_client.v2.model.security_agent_skill_status import SecurityAgentSkillStatus
from datadog_api_client.v2.model.security_agent_skill_type import SecurityAgentSkillType

body = SecurityAgentSkillCreateRequest(
    data=SecurityAgentSkillCreateData(
        type=SecurityAgentSkillType.SKILLS,
        attributes=SecurityAgentSkillCreateAttributes(
            name="Example-Bits-Security-Analyst",
            content="1. Check the user's recent VPN logins.\n2. Ask the user to confirm the login. Example-Bits-Security-Analyst",
            tags=[
                "source:okta",
            ],
            status=SecurityAgentSkillStatus.DISABLED,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_security_agent_skill"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.create_security_agent_skill(body=body)

    print(response)
