"""
Update an Azure OpenAI integration account returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.azure_open_ai_integration_api import AzureOpenAIIntegrationApi
from datadog_api_client.v2.model.azure_open_ai_integration_account_bearer_token_auth_type import (
    AzureOpenAIIntegrationAccountBearerTokenAuthType,
)
from datadog_api_client.v2.model.azure_open_ai_integration_account_bearer_token_auth_update import (
    AzureOpenAIIntegrationAccountBearerTokenAuthUpdate,
)
from datadog_api_client.v2.model.azure_open_ai_integration_account_settings_update import (
    AzureOpenAIIntegrationAccountSettingsUpdate,
)
from datadog_api_client.v2.model.azure_open_ai_integration_account_update_attributes import (
    AzureOpenAIIntegrationAccountUpdateAttributes,
)
from datadog_api_client.v2.model.azure_open_ai_integration_account_update_data import (
    AzureOpenAIIntegrationAccountUpdateData,
)
from datadog_api_client.v2.model.azure_open_ai_integration_account_update_request import (
    AzureOpenAIIntegrationAccountUpdateRequest,
)
from datadog_api_client.v2.model.integration_account_type import IntegrationAccountType

body = AzureOpenAIIntegrationAccountUpdateRequest(
    data=AzureOpenAIIntegrationAccountUpdateData(
        attributes=AzureOpenAIIntegrationAccountUpdateAttributes(
            name="azure-openai-acme",
            authentication=AzureOpenAIIntegrationAccountBearerTokenAuthUpdate(
                auth_type=AzureOpenAIIntegrationAccountBearerTokenAuthType.BEARER_TOKEN,
                token="your-token",
            ),
            settings=AzureOpenAIIntegrationAccountSettingsUpdate(
                resource_id="my-openai-resource",
                deployment_id="gpt-4o-evaluations",
                model_version="2024-08-01-preview",
            ),
        ),
        id="9e2b5d71-3c8a-4f16-b7d4-0a6e1c9f2d58",
        type=IntegrationAccountType.INTEGRATION_ACCOUNT,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_azure_open_ai_integration_account"] = True
with ApiClient(configuration) as api_client:
    api_instance = AzureOpenAIIntegrationApi(api_client)
    response = api_instance.update_azure_open_ai_integration_account(account_id="account_id", body=body)

    print(response)
