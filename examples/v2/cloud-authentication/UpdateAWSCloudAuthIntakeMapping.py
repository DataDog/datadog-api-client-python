"""
Update an AWS cloud authentication intake mapping returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.cloud_authentication_api import CloudAuthenticationApi
from datadog_api_client.v2.model.aws_cloud_auth_intake_mapping_type import AWSCloudAuthIntakeMappingType
from datadog_api_client.v2.model.aws_cloud_auth_intake_mapping_update_attributes import (
    AWSCloudAuthIntakeMappingUpdateAttributes,
)
from datadog_api_client.v2.model.aws_cloud_auth_intake_mapping_update_data import AWSCloudAuthIntakeMappingUpdateData
from datadog_api_client.v2.model.aws_cloud_auth_intake_mapping_update_request import (
    AWSCloudAuthIntakeMappingUpdateRequest,
)

body = AWSCloudAuthIntakeMappingUpdateRequest(
    data=AWSCloudAuthIntakeMappingUpdateData(
        id="c5c758c6-18c2-4484-ae3f-46b84128404a",
        type=AWSCloudAuthIntakeMappingType.AWS_CLOUD_AUTH_INTAKE_MAPPING,
        attributes=AWSCloudAuthIntakeMappingUpdateAttributes(
            arn_pattern="arn:aws:sts::123456789012:assumed-role/DatadogAgentRole/*",
            capabilities=[
                "par_enrollment",
                "remote_config",
            ],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_aws_cloud_auth_intake_mapping"] = True
with ApiClient(configuration) as api_client:
    api_instance = CloudAuthenticationApi(api_client)
    response = api_instance.update_aws_cloud_auth_intake_mapping(intake_mapping_id="intake_mapping_id", body=body)

    print(response)
