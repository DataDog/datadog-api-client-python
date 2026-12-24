# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ActionPlatformSavedActionAttributesVisibility(ModelSimple):
    """
    Saved action visibility.

    :param value: Must be one of ["USER", "ORG"].
    :type value: str
    """

    allowed_values = {
        "USER",
        "ORG",
    }
    USER: ClassVar["ActionPlatformSavedActionAttributesVisibility"]
    ORG: ClassVar["ActionPlatformSavedActionAttributesVisibility"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ActionPlatformSavedActionAttributesVisibility.USER = ActionPlatformSavedActionAttributesVisibility("USER")
ActionPlatformSavedActionAttributesVisibility.ORG = ActionPlatformSavedActionAttributesVisibility("ORG")
