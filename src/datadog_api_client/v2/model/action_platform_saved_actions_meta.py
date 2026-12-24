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
    from datadog_api_client.v2.model.action_platform_saved_action_page import ActionPlatformSavedActionPage


class ActionPlatformSavedActionsMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.action_platform_saved_action_page import ActionPlatformSavedActionPage

        return {
            "page": (ActionPlatformSavedActionPage,),
        }

    attribute_map = {
        "page": "page",
    }

    def __init__(self_, page: ActionPlatformSavedActionPage, **kwargs):
        """
        Saved action pagination metadata.

        :param page: Saved action page counts. Property names use camel case.
        :type page: ActionPlatformSavedActionPage
        """
        super().__init__(kwargs)

        self_.page = page
