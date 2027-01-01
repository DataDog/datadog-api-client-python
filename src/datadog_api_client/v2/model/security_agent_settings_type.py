# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentSettingsType(ModelSimple):
    """
    Type of the Bits Security Analyst settings resource.

    :param value: If omitted defaults to "settings". Must be one of ["settings"].
    :type value: str
    """

    allowed_values = {
        "settings",
    }
    SETTINGS: ClassVar["SecurityAgentSettingsType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSettingsType.SETTINGS = SecurityAgentSettingsType("settings")
