"""
List cloud integration accounts returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.cloud_integrations_api import CloudIntegrationsApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["list_cloud_integration_accounts"] = True
with ApiClient(configuration) as api_client:
    api_instance = CloudIntegrationsApi(api_client)
    response = api_instance.list_cloud_integration_accounts(
        integration="integration",
    )

    print(response)
