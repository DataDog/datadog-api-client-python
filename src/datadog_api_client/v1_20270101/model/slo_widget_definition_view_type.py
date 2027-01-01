# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SLOWidgetDefinitionViewType(ModelSimple):
    """
    SLOWidget Definition View Type.

    :param value: If omitted defaults to "detail". Must be one of ["detail"].
    :type value: str
    """

    allowed_values = {
        "detail",
    }
    DETAIL: ClassVar["SLOWidgetDefinitionViewType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SLOWidgetDefinitionViewType.DETAIL = SLOWidgetDefinitionViewType("detail")
