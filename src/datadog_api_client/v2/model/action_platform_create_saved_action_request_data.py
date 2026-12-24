# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.action_platform_create_saved_action_request_attributes import (
        ActionPlatformCreateSavedActionRequestAttributes,
    )


class ActionPlatformCreateSavedActionRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.action_platform_create_saved_action_request_attributes import (
            ActionPlatformCreateSavedActionRequestAttributes,
        )

        return {
            "attributes": (ActionPlatformCreateSavedActionRequestAttributes,),
            "type": (str,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: ActionPlatformCreateSavedActionRequestAttributes, type: str, **kwargs):
        """
        Request resource.

        :param attributes: Request attributes.
        :type attributes: ActionPlatformCreateSavedActionRequestAttributes

        :param type: JSON:API resource type. Request and response type values can differ.
        :type type: str
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
