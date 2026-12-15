# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityIaCCustomRuleSeverity(ModelSimple):
    """
    The severity of the findings that the rule reports.
        - `critical`: The highest severity.
        - `high`: The second highest severity.
        - `medium`: The middle severity.
        - `low`: The second lowest severity.
        - `info`: The lowest severity, for informational findings.

    :param value: Must be one of ["critical", "high", "medium", "low", "info"].
    :type value: str
    """

    allowed_values = {
        "critical",
        "high",
        "medium",
        "low",
        "info",
    }
    CRITICAL: ClassVar["SecurityIaCCustomRuleSeverity"]
    HIGH: ClassVar["SecurityIaCCustomRuleSeverity"]
    MEDIUM: ClassVar["SecurityIaCCustomRuleSeverity"]
    LOW: ClassVar["SecurityIaCCustomRuleSeverity"]
    INFO: ClassVar["SecurityIaCCustomRuleSeverity"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityIaCCustomRuleSeverity.CRITICAL = SecurityIaCCustomRuleSeverity("critical")
SecurityIaCCustomRuleSeverity.HIGH = SecurityIaCCustomRuleSeverity("high")
SecurityIaCCustomRuleSeverity.MEDIUM = SecurityIaCCustomRuleSeverity("medium")
SecurityIaCCustomRuleSeverity.LOW = SecurityIaCCustomRuleSeverity("low")
SecurityIaCCustomRuleSeverity.INFO = SecurityIaCCustomRuleSeverity("info")
