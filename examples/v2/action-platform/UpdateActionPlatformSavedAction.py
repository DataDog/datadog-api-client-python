"""
Update a saved action returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.action_platform_api import ActionPlatformApi
from datadog_api_client.v2.model.action_platform_update_saved_action_request import (
    ActionPlatformUpdateSavedActionRequest,
)
from datadog_api_client.v2.model.action_platform_update_saved_action_request_attributes import (
    ActionPlatformUpdateSavedActionRequestAttributes,
)
from datadog_api_client.v2.model.action_platform_update_saved_action_request_data import (
    ActionPlatformUpdateSavedActionRequestData,
)

# there is a valid "saved_action" in the system
SAVED_ACTION_DATA_ID = environ["SAVED_ACTION_DATA_ID"]

body = ActionPlatformUpdateSavedActionRequest(
    data=ActionPlatformUpdateSavedActionRequestData(
        type="saved_actions",
        attributes=ActionPlatformUpdateSavedActionRequestAttributes(
            name="Updated saved action exampleactionplatform",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ActionPlatformApi(api_client)
    response = api_instance.update_action_platform_saved_action(saved_action_id=SAVED_ACTION_DATA_ID, body=body)

    print(response)
