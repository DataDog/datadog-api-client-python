"""
ListActionPlatformBundles returns a collection
"""

from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.action_platform_api import ActionPlatformApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = ActionPlatformApi(api_client)
    response = api_instance.list_action_platform_bundles()

    print(response)
