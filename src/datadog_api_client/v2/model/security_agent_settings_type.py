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
    Resource type for Bits Security Analyst settings.

    :param value: If omitted defaults to "security_agent_settings". Must be one of ["security_agent_settings"].
    :type value: str
    """

    allowed_values = {
        "security_agent_settings",
    }
    SECURITY_AGENT_SETTINGS: ClassVar["SecurityAgentSettingsType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSettingsType.SECURITY_AGENT_SETTINGS = SecurityAgentSettingsType("security_agent_settings")
