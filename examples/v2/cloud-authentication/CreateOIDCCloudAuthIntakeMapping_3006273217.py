"""
Create a Custom OIDC intake mapping with workload capabilities
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.cloud_authentication_api import CloudAuthenticationApi
from datadog_api_client.v2.model.oidc_cloud_auth_claim_match_mode import OIDCCloudAuthClaimMatchMode
from datadog_api_client.v2.model.oidc_cloud_auth_claim_matcher_create import OIDCCloudAuthClaimMatcherCreate
from datadog_api_client.v2.model.oidc_cloud_auth_intake_mapping_create_attributes import (
    OIDCCloudAuthIntakeMappingCreateAttributes,
)
from datadog_api_client.v2.model.oidc_cloud_auth_intake_mapping_create_data import OIDCCloudAuthIntakeMappingCreateData
from datadog_api_client.v2.model.oidc_cloud_auth_intake_mapping_create_request import (
    OIDCCloudAuthIntakeMappingCreateRequest,
)
from datadog_api_client.v2.model.oidc_cloud_auth_intake_mapping_type import OIDCCloudAuthIntakeMappingType

# there is a valid "oidc_cloud_auth_provider" in the system
OIDC_CLOUD_AUTH_PROVIDER_DATA_ID = environ["OIDC_CLOUD_AUTH_PROVIDER_DATA_ID"]

body = OIDCCloudAuthIntakeMappingCreateRequest(
    data=OIDCCloudAuthIntakeMappingCreateData(
        type=OIDCCloudAuthIntakeMappingType.CUSTOM_OIDC_INTAKE_MAPPING,
        attributes=OIDCCloudAuthIntakeMappingCreateAttributes(
            provider_id=OIDC_CLOUD_AUTH_PROVIDER_DATA_ID,
            claim_matchers=[
                OIDCCloudAuthClaimMatcherCreate(
                    claim="sub",
                    mode=OIDCCloudAuthClaimMatchMode.EXACT,
                    values=[
                        "system:serviceaccount:agents:example-par-agent",
                    ],
                ),
            ],
            capabilities=[
                "par_enrollment",
            ],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_oidc_cloud_auth_intake_mapping"] = True
with ApiClient(configuration) as api_client:
    api_instance = CloudAuthenticationApi(api_client)
    response = api_instance.create_oidc_cloud_auth_intake_mapping(body=body)

    print(response)
