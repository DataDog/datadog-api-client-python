"""
Update a cloud integration account returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.cloud_integrations_api import CloudIntegrationsApi
from datadog_api_client.v2.model.cloud_integration_account_secrets import CloudIntegrationAccountSecrets
from datadog_api_client.v2.model.cloud_integration_account_settings import CloudIntegrationAccountSettings
from datadog_api_client.v2.model.cloud_integration_account_type import CloudIntegrationAccountType
from datadog_api_client.v2.model.cloud_integration_account_update_attributes import (
    CloudIntegrationAccountUpdateAttributes,
)
from datadog_api_client.v2.model.cloud_integration_account_update_data import CloudIntegrationAccountUpdateData
from datadog_api_client.v2.model.cloud_integration_account_update_request import CloudIntegrationAccountUpdateRequest

body = CloudIntegrationAccountUpdateRequest(
    data=CloudIntegrationAccountUpdateData(
        attributes=CloudIntegrationAccountUpdateAttributes(
            name="nebius-prod-renamed",
            settings=CloudIntegrationAccountSettings([("region", "us-1")]),
            secrets=CloudIntegrationAccountSecrets([("access_token", "my-access-token")]),
        ),
        id="1af25599-a5ca-4885-9aca-f4b7ee3f7e01",
        type=CloudIntegrationAccountType.ACCOUNT,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_cloud_integration_account"] = True
with ApiClient(configuration) as api_client:
    api_instance = CloudIntegrationsApi(api_client)
    response = api_instance.update_cloud_integration_account(
        integration="integration", account_id="account_id", body=body
    )

    print(response)
