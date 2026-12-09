# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentGuidanceVersionType(ModelSimple):
    """
    Resource type for a Bits Security Analyst guidance version.

    :param value: If omitted defaults to "guidance_version". Must be one of ["guidance_version"].
    :type value: str
    """

    allowed_values = {
        "guidance_version",
    }
    GUIDANCE_VERSION: ClassVar["SecurityAgentGuidanceVersionType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentGuidanceVersionType.GUIDANCE_VERSION = SecurityAgentGuidanceVersionType("guidance_version")
