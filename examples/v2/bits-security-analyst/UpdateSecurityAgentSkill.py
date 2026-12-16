"""
Update a skill returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_skill_status import SecurityAgentSkillStatus
from datadog_api_client.v2.model.security_agent_skill_type import SecurityAgentSkillType
from datadog_api_client.v2.model.security_agent_skill_update_attributes import SecurityAgentSkillUpdateAttributes
from datadog_api_client.v2.model.security_agent_skill_update_data import SecurityAgentSkillUpdateData
from datadog_api_client.v2.model.security_agent_skill_update_request import SecurityAgentSkillUpdateRequest

# there is a valid "skill" in the system
SKILL_DATA_ATTRIBUTES_NAME = environ["SKILL_DATA_ATTRIBUTES_NAME"]
SKILL_DATA_ID = environ["SKILL_DATA_ID"]

body = SecurityAgentSkillUpdateRequest(
    data=SecurityAgentSkillUpdateData(
        id=SKILL_DATA_ID,
        type=SecurityAgentSkillType.SKILLS,
        attributes=SecurityAgentSkillUpdateAttributes(
            name=SKILL_DATA_ATTRIBUTES_NAME,
            content="1. Check the user's recent VPN logins.\n2. Check the device posture.\n3. Ask the user to confirm the login. Example-Bits-Security-Analyst",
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
configuration.unstable_operations["update_security_agent_skill"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_skill(knowledge_id=SKILL_DATA_ID, body=body)

    print(response)
