# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.action_platform_saved_action_request_snippet import (
        ActionPlatformSavedActionRequestSnippet,
    )
    from datadog_api_client.v2.model.action_platform_saved_action_attributes_visibility import (
        ActionPlatformSavedActionAttributesVisibility,
    )


class ActionPlatformUpdateSavedActionRequestAttributes(ModelNormal):
    validations = {
        "description": {
            "max_length": 300,
        },
        "name": {
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.action_platform_saved_action_request_snippet import (
            ActionPlatformSavedActionRequestSnippet,
        )
        from datadog_api_client.v2.model.action_platform_saved_action_attributes_visibility import (
            ActionPlatformSavedActionAttributesVisibility,
        )

        return {
            "action_display_name": (str,),
            "action_fqn": (str,),
            "description": (str,),
            "name": (str,),
            "snippet_data": (ActionPlatformSavedActionRequestSnippet,),
            "visibility": (ActionPlatformSavedActionAttributesVisibility,),
        }

    attribute_map = {
        "action_display_name": "actionDisplayName",
        "action_fqn": "actionFqn",
        "description": "description",
        "name": "name",
        "snippet_data": "snippetData",
        "visibility": "visibility",
    }

    def __init__(
        self_,
        name: str,
        action_display_name: Union[str, UnsetType] = unset,
        action_fqn: Union[str, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        snippet_data: Union[ActionPlatformSavedActionRequestSnippet, UnsetType] = unset,
        visibility: Union[ActionPlatformSavedActionAttributesVisibility, UnsetType] = unset,
        **kwargs,
    ):
        """
        Update attributes. A nonempty name is required, even for partial updates.

        :param action_display_name: Action display name.
        :type action_display_name: str, optional

        :param action_fqn: Fully qualified action name.
        :type action_fqn: str, optional

        :param description: Saved action description.
        :type description: str, optional

        :param name: Saved action name.
        :type name: str

        :param snippet_data: Saved action configuration supplied on write. The integration is computed by the server.
        :type snippet_data: ActionPlatformSavedActionRequestSnippet, optional

        :param visibility: Saved action visibility.
        :type visibility: ActionPlatformSavedActionAttributesVisibility, optional
        """
        if action_display_name is not unset:
            kwargs["action_display_name"] = action_display_name
        if action_fqn is not unset:
            kwargs["action_fqn"] = action_fqn
        if description is not unset:
            kwargs["description"] = description
        if snippet_data is not unset:
            kwargs["snippet_data"] = snippet_data
        if visibility is not unset:
            kwargs["visibility"] = visibility
        super().__init__(kwargs)

        self_.name = name
