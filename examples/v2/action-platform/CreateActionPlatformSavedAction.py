"""
Create a saved action returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.action_platform_api import ActionPlatformApi
from datadog_api_client.v2.model.action_platform_create_saved_action_request import (
    ActionPlatformCreateSavedActionRequest,
)
from datadog_api_client.v2.model.action_platform_create_saved_action_request_attributes import (
    ActionPlatformCreateSavedActionRequestAttributes,
)
from datadog_api_client.v2.model.action_platform_create_saved_action_request_data import (
    ActionPlatformCreateSavedActionRequestData,
)
from datadog_api_client.v2.model.action_platform_saved_action_attributes_visibility import (
    ActionPlatformSavedActionAttributesVisibility,
)
from datadog_api_client.v2.model.action_platform_saved_action_input import ActionPlatformSavedActionInput
from datadog_api_client.v2.model.action_platform_saved_action_request_snippet import (
    ActionPlatformSavedActionRequestSnippet,
)

body = ActionPlatformCreateSavedActionRequest(
    data=ActionPlatformCreateSavedActionRequestData(
        attributes=ActionPlatformCreateSavedActionRequestAttributes(
            action_display_name="HTTP request",
            action_fqn="com.datadoghq.http.request",
            description="example",
            name="HTTP request",
            snippet_data=ActionPlatformSavedActionRequestSnippet(
                action_inputs=[
                    ActionPlatformSavedActionInput(
                        name="url",
                    ),
                ],
                connection_id="example",
            ),
            visibility=ActionPlatformSavedActionAttributesVisibility.USER,
        ),
        type="snippets",
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ActionPlatformApi(api_client)
    response = api_instance.create_action_platform_saved_action(body=body)

    print(response)
