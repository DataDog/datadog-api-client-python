# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentMinimumSeverity(ModelSimple):
    """
    The lowest signal severity that Bits Security Analyst investigates automatically. It is `medium` until the
        organization changes it, and goes back to `medium` when Bits Security Analyst is turned off. It does not turn
        on any detection rule: a lower severity adds investigations only for rules that Bits Security Analyst is
        already turned on for. The query filter and the supported sources still apply. It does not apply to
        investigations started by a person or through the API.

    :param value: Must be one of ["info", "low", "medium", "high", "critical"].
    :type value: str
    """

    allowed_values = {
        "info",
        "low",
        "medium",
        "high",
        "critical",
    }
    INFO: ClassVar["SecurityAgentMinimumSeverity"]
    LOW: ClassVar["SecurityAgentMinimumSeverity"]
    MEDIUM: ClassVar["SecurityAgentMinimumSeverity"]
    HIGH: ClassVar["SecurityAgentMinimumSeverity"]
    CRITICAL: ClassVar["SecurityAgentMinimumSeverity"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentMinimumSeverity.INFO = SecurityAgentMinimumSeverity("info")
SecurityAgentMinimumSeverity.LOW = SecurityAgentMinimumSeverity("low")
SecurityAgentMinimumSeverity.MEDIUM = SecurityAgentMinimumSeverity("medium")
SecurityAgentMinimumSeverity.HIGH = SecurityAgentMinimumSeverity("high")
SecurityAgentMinimumSeverity.CRITICAL = SecurityAgentMinimumSeverity("critical")
