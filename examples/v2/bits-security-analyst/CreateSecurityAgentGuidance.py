"""
Create guidance returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_guidance_create_attributes import SecurityAgentGuidanceCreateAttributes
from datadog_api_client.v2.model.security_agent_guidance_create_data import SecurityAgentGuidanceCreateData
from datadog_api_client.v2.model.security_agent_guidance_create_request import SecurityAgentGuidanceCreateRequest
from datadog_api_client.v2.model.security_agent_guidance_status import SecurityAgentGuidanceStatus
from datadog_api_client.v2.model.security_agent_guidance_type import SecurityAgentGuidanceType

body = SecurityAgentGuidanceCreateRequest(
    data=SecurityAgentGuidanceCreateData(
        attributes=SecurityAgentGuidanceCreateAttributes(
            content="1. Check whether the user has an approved travel ticket. 2. Verify MFA method and device posture.",
            name="Okta impossible travel triage",
            status=SecurityAgentGuidanceStatus.ENABLED,
            tags=[
                "source:okta",
            ],
        ),
        type=SecurityAgentGuidanceType.GUIDANCE,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_security_agent_guidance"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.create_security_agent_guidance(body=body)

    print(response)
