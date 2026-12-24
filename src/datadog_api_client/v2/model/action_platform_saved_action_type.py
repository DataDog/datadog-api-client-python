# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ActionPlatformSavedActionType(ModelSimple):
    """
    Resource type.

    :param value: If omitted defaults to "saved_actions". Must be one of ["saved_actions"].
    :type value: str
    """

    allowed_values = {
        "saved_actions",
    }
    SAVED_ACTIONS: ClassVar["ActionPlatformSavedActionType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ActionPlatformSavedActionType.SAVED_ACTIONS = ActionPlatformSavedActionType("saved_actions")
