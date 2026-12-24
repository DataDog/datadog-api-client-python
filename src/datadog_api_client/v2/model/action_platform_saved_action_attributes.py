# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.action_platform_saved_action_snippet import ActionPlatformSavedActionSnippet
    from datadog_api_client.v2.model.action_platform_saved_action_attributes_visibility import (
        ActionPlatformSavedActionAttributesVisibility,
    )


class ActionPlatformSavedActionAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.action_platform_saved_action_snippet import ActionPlatformSavedActionSnippet
        from datadog_api_client.v2.model.action_platform_saved_action_attributes_visibility import (
            ActionPlatformSavedActionAttributesVisibility,
        )

        return {
            "action_display_name": (str,),
            "action_fqn": (str,),
            "created_at": (datetime,),
            "description": (str,),
            "name": (str,),
            "snippet_data": (ActionPlatformSavedActionSnippet,),
            "updated_at": (datetime,),
            "visibility": (ActionPlatformSavedActionAttributesVisibility,),
        }

    attribute_map = {
        "action_display_name": "actionDisplayName",
        "action_fqn": "actionFqn",
        "created_at": "createdAt",
        "description": "description",
        "name": "name",
        "snippet_data": "snippetData",
        "updated_at": "updatedAt",
        "visibility": "visibility",
    }

    def __init__(
        self_,
        action_display_name: Union[str, UnsetType] = unset,
        action_fqn: Union[str, UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        snippet_data: Union[ActionPlatformSavedActionSnippet, UnsetType] = unset,
        updated_at: Union[datetime, UnsetType] = unset,
        visibility: Union[ActionPlatformSavedActionAttributesVisibility, UnsetType] = unset,
        **kwargs,
    ):
        """
        Saved action attributes. Property names use camel case.

        :param action_display_name: Action display name.
        :type action_display_name: str, optional

        :param action_fqn: Fully qualified action name.
        :type action_fqn: str, optional

        :param created_at: Creation time.
        :type created_at: datetime, optional

        :param description: Saved action description.
        :type description: str, optional

        :param name: Saved action name.
        :type name: str, optional

        :param snippet_data: Reusable action configuration.
        :type snippet_data: ActionPlatformSavedActionSnippet, optional

        :param updated_at: Last update time.
        :type updated_at: datetime, optional

        :param visibility: Saved action visibility.
        :type visibility: ActionPlatformSavedActionAttributesVisibility, optional
        """
        if action_display_name is not unset:
            kwargs["action_display_name"] = action_display_name
        if action_fqn is not unset:
            kwargs["action_fqn"] = action_fqn
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if description is not unset:
            kwargs["description"] = description
        if name is not unset:
            kwargs["name"] = name
        if snippet_data is not unset:
            kwargs["snippet_data"] = snippet_data
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        if visibility is not unset:
            kwargs["visibility"] = visibility
        super().__init__(kwargs)
