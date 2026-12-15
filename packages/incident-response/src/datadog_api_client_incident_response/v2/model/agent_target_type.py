# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AgentTargetType(ModelSimple):
    """
    Indicates that the resource is an `agent` target. This feature is in preview and is subject to change. Contact [Datadog Support](https://docs.datadoghq.com/help/) for access.

    :param value: If omitted defaults to "agent". Must be one of ["agent"].
    :type value: str
    """

    allowed_values = {
        "agent",
    }
    AGENT: ClassVar["AgentTargetType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AgentTargetType.AGENT = AgentTargetType("agent")
