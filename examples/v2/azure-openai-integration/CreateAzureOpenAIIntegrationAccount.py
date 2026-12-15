"""
Create an Azure OpenAI integration account returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.azure_open_ai_integration_api import AzureOpenAIIntegrationApi
from datadog_api_client.v2.model.azure_open_ai_integration_account_bearer_token_auth_request import (
    AzureOpenAIIntegrationAccountBearerTokenAuthRequest,
)
from datadog_api_client.v2.model.azure_open_ai_integration_account_bearer_token_auth_type import (
    AzureOpenAIIntegrationAccountBearerTokenAuthType,
)
from datadog_api_client.v2.model.azure_open_ai_integration_account_create_attributes import (
    AzureOpenAIIntegrationAccountCreateAttributes,
)
from datadog_api_client.v2.model.azure_open_ai_integration_account_create_data import (
    AzureOpenAIIntegrationAccountCreateData,
)
from datadog_api_client.v2.model.azure_open_ai_integration_account_create_request import (
    AzureOpenAIIntegrationAccountCreateRequest,
)
from datadog_api_client.v2.model.azure_open_ai_integration_account_settings_request import (
    AzureOpenAIIntegrationAccountSettingsRequest,
)
from datadog_api_client.v2.model.integration_account_type import IntegrationAccountType

body = AzureOpenAIIntegrationAccountCreateRequest(
    data=AzureOpenAIIntegrationAccountCreateData(
        attributes=AzureOpenAIIntegrationAccountCreateAttributes(
            name="azure-openai-acme",
            authentication=AzureOpenAIIntegrationAccountBearerTokenAuthRequest(
                auth_type=AzureOpenAIIntegrationAccountBearerTokenAuthType.BEARER_TOKEN,
                token="your-token",
            ),
            settings=AzureOpenAIIntegrationAccountSettingsRequest(
                resource_id="my-openai-resource",
                deployment_id="gpt-4o-evaluations",
                model_version="2024-08-01-preview",
            ),
        ),
        type=IntegrationAccountType.INTEGRATION_ACCOUNT,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_azure_open_ai_integration_account"] = True
with ApiClient(configuration) as api_client:
    api_instance = AzureOpenAIIntegrationApi(api_client)
    response = api_instance.create_azure_open_ai_integration_account(body=body)

    print(response)
