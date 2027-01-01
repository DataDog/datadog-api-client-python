# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class HostMapWidgetDefinitionNodeType(ModelSimple):
    """
    Deprecated - Only used by the legacy metric-based format. Use `node_type` inside `requests` instead.

    :param value: Must be one of ["container", "host"].
    :type value: str
    """

    allowed_values = {
        "container",
        "host",
    }
    CONTAINER: ClassVar["HostMapWidgetDefinitionNodeType"]
    HOST: ClassVar["HostMapWidgetDefinitionNodeType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


HostMapWidgetDefinitionNodeType.CONTAINER = HostMapWidgetDefinitionNodeType("container")
HostMapWidgetDefinitionNodeType.HOST = HostMapWidgetDefinitionNodeType("host")
