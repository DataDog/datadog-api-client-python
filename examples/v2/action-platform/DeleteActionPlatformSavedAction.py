"""
Delete a saved action returns "No Content" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.action_platform_api import ActionPlatformApi

# there is a valid "saved_action" in the system
SAVED_ACTION_DATA_ID = environ["SAVED_ACTION_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ActionPlatformApi(api_client)
    api_instance.delete_action_platform_saved_action(
        saved_action_id=SAVED_ACTION_DATA_ID,
    )
