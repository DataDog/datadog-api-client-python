"""
Update guidance returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_security_analyst_api import BitsSecurityAnalystApi
from datadog_api_client.v2.model.security_agent_guidance_status import SecurityAgentGuidanceStatus
from datadog_api_client.v2.model.security_agent_guidance_type import SecurityAgentGuidanceType
from datadog_api_client.v2.model.security_agent_guidance_update_attributes import SecurityAgentGuidanceUpdateAttributes
from datadog_api_client.v2.model.security_agent_guidance_update_data import SecurityAgentGuidanceUpdateData
from datadog_api_client.v2.model.security_agent_guidance_update_request import SecurityAgentGuidanceUpdateRequest

body = SecurityAgentGuidanceUpdateRequest(
    data=SecurityAgentGuidanceUpdateData(
        attributes=SecurityAgentGuidanceUpdateAttributes(
            content="1. Check approved travel tickets. 2. Verify MFA method and device posture.",
            expected_version=1,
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
configuration.unstable_operations["update_security_agent_guidance"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsSecurityAnalystApi(api_client)
    response = api_instance.update_security_agent_guidance(guidance_id="guidance_id", body=body)

    print(response)
