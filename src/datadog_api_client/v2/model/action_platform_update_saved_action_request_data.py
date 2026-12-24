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
    from datadog_api_client.v2.model.action_platform_update_saved_action_request_attributes import (
        ActionPlatformUpdateSavedActionRequestAttributes,
    )


class ActionPlatformUpdateSavedActionRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.action_platform_update_saved_action_request_attributes import (
            ActionPlatformUpdateSavedActionRequestAttributes,
        )

        return {
            "attributes": (ActionPlatformUpdateSavedActionRequestAttributes,),
            "id": (str,),
            "type": (str,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ActionPlatformUpdateSavedActionRequestAttributes,
        type: str,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Request resource. The path parameter selects the action to update.

        :param attributes: Update attributes. A nonempty name is required, even for partial updates.
        :type attributes: ActionPlatformUpdateSavedActionRequestAttributes

        :param id: Optional saved action identifier. The server selects the action using the path parameter.
        :type id: str, optional

        :param type: JSON:API resource type. Request and response type values can differ.
        :type type: str
        """
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
