"""
List saved actions returns "OK" response with pagination
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.action_platform_api import ActionPlatformApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ActionPlatformApi(api_client)
    items = api_instance.list_action_platform_saved_actions_with_pagination()
    for item in items:
        print(item)
