"""
Validate AWS managed policy returns "AWS managed policy validation result" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.aws_integration_api import AWSIntegrationApi
from datadog_api_client.v2.model.aws_managed_policy_validation_request import AWSManagedPolicyValidationRequest
from datadog_api_client.v2.model.aws_managed_policy_validation_request_attributes import (
    AWSManagedPolicyValidationRequestAttributes,
)
from datadog_api_client.v2.model.aws_managed_policy_validation_request_data import AWSManagedPolicyValidationRequestData
from datadog_api_client.v2.model.aws_managed_policy_validation_type import AWSManagedPolicyValidationType

body = AWSManagedPolicyValidationRequest(
    data=AWSManagedPolicyValidationRequestData(
        attributes=AWSManagedPolicyValidationRequestAttributes(
            account_id="123456789012",
            managed_policy_name="SecurityAudit",
        ),
        type=AWSManagedPolicyValidationType.MANAGED_POLICY_VALIDATION,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["validate_aws_managed_policy"] = True
with ApiClient(configuration) as api_client:
    api_instance = AWSIntegrationApi(api_client)
    response = api_instance.validate_aws_managed_policy(body=body)

    print(response)
