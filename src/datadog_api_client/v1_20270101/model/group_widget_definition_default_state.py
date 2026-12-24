# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GroupWidgetDefinitionDefaultState(ModelSimple):
    """
    Group Widget Definition Default State.

    :param value: Must be one of ["open", "closed"].
    :type value: str
    """

    allowed_values = {
        "open",
        "closed",
    }
    OPEN: ClassVar["GroupWidgetDefinitionDefaultState"]
    CLOSED: ClassVar["GroupWidgetDefinitionDefaultState"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GroupWidgetDefinitionDefaultState.OPEN = GroupWidgetDefinitionDefaultState("open")
GroupWidgetDefinitionDefaultState.CLOSED = GroupWidgetDefinitionDefaultState("closed")
