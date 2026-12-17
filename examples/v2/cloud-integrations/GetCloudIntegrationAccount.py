"""
Get a cloud integration account returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.cloud_integrations_api import CloudIntegrationsApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_cloud_integration_account"] = True
with ApiClient(configuration) as api_client:
    api_instance = CloudIntegrationsApi(api_client)
    response = api_instance.get_cloud_integration_account(
        integration="integration",
        account_id="account_id",
    )

    print(response)
