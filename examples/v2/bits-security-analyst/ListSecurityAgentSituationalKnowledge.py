"""
List situational knowledge returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi

# there is a valid "situational_knowledge" in the system
SITUATIONAL_KNOWLEDGE_DATA_ID = environ["SITUATIONAL_KNOWLEDGE_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_security_agent_situational_knowledge"] = True
configuration.unstable_operations["list_security_agent_situational_knowledge"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.list_security_agent_situational_knowledge(
        filter_id=[
            SITUATIONAL_KNOWLEDGE_DATA_ID,
        ],
    )

    print(response)
