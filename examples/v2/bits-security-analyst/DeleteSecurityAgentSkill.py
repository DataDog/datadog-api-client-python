"""
Delete a skill returns "No Content" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi

# there is a valid "skill" in the system
SKILL_DATA_ID = environ["SKILL_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_security_agent_skill"] = True
configuration.unstable_operations["delete_security_agent_skill"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    api_instance.delete_security_agent_skill(
        knowledge_id=SKILL_DATA_ID,
    )
