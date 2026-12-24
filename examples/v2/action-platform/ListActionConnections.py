"""
List action connections returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.action_platform_api import ActionPlatformApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ActionPlatformApi(api_client)
    response = api_instance.list_action_connections()

    print(response)
