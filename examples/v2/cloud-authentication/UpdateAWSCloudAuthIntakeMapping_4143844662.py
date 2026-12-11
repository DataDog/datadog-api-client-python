"""
Update AWS intake mapping ARN pattern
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

# there is a valid "aws_cloud_auth_intake_mapping_with_par" in the system
AWS_CLOUD_AUTH_INTAKE_MAPPING_WITH_PAR_DATA_ID = environ["AWS_CLOUD_AUTH_INTAKE_MAPPING_WITH_PAR_DATA_ID"]

# there is an integrated AWS test account for WIF
AWS_WIF_ACCOUNT_V2_DATA_0_ATTRIBUTES_AWS_ACCOUNT_ID = environ["AWS_WIF_ACCOUNT_V2_DATA_0_ATTRIBUTES_AWS_ACCOUNT_ID"]

body = AWSCloudAuthIntakeMappingUpdateRequest(
    data=AWSCloudAuthIntakeMappingUpdateData(
        type=AWSCloudAuthIntakeMappingType.AWS_CLOUD_AUTH_INTAKE_MAPPING,
        attributes=AWSCloudAuthIntakeMappingUpdateAttributes(
            arn_pattern="arn:aws:sts::123456789012:assumed-role/DatadogAgent-updated-de20b7e944abfac3/*",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_aws_cloud_auth_intake_mapping"] = True
with ApiClient(configuration) as api_client:
    api_instance = CloudAuthenticationApi(api_client)
    response = api_instance.update_aws_cloud_auth_intake_mapping(
        intake_mapping_id=AWS_CLOUD_AUTH_INTAKE_MAPPING_WITH_PAR_DATA_ID, body=body
    )

    print(response)
