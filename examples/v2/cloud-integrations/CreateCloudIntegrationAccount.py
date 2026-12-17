"""
Create a cloud integration account returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.cloud_integrations_api import CloudIntegrationsApi
from datadog_api_client.v2.model.cloud_integration_account_create_attributes import (
    CloudIntegrationAccountCreateAttributes,
)
from datadog_api_client.v2.model.cloud_integration_account_create_data import CloudIntegrationAccountCreateData
from datadog_api_client.v2.model.cloud_integration_account_create_request import CloudIntegrationAccountCreateRequest
from datadog_api_client.v2.model.cloud_integration_account_secrets import CloudIntegrationAccountSecrets
from datadog_api_client.v2.model.cloud_integration_account_settings import CloudIntegrationAccountSettings
from datadog_api_client.v2.model.cloud_integration_account_type import CloudIntegrationAccountType

body = CloudIntegrationAccountCreateRequest(
    data=CloudIntegrationAccountCreateData(
        attributes=CloudIntegrationAccountCreateAttributes(
            name="nebius-prod",
            settings=CloudIntegrationAccountSettings([("region", "us-1")]),
            secrets=CloudIntegrationAccountSecrets([("access_token", "my-access-token")]),
        ),
        type=CloudIntegrationAccountType.ACCOUNT,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_cloud_integration_account"] = True
with ApiClient(configuration) as api_client:
    api_instance = CloudIntegrationsApi(api_client)
    response = api_instance.create_cloud_integration_account(integration="integration", body=body)

    print(response)
