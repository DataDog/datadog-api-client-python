"""
List Azure OpenAI integration accounts returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.azure_open_ai_integration_api import AzureOpenAIIntegrationApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["list_azure_open_ai_integration_accounts"] = True
with ApiClient(configuration) as api_client:
    api_instance = AzureOpenAIIntegrationApi(api_client)
    response = api_instance.list_azure_open_ai_integration_accounts()

    print(response)
