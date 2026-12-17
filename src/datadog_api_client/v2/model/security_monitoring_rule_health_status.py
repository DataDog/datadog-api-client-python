# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringRuleHealthStatus(ModelSimple):
    """
    The health status of a rule.
        - `UNSUPPORTED`: the rule has no health data.
        - `MONITORING`: no issue was found with the fields the rule relies on.
        - `NEEDS_ATTENTION`: one or more fields the rule relies on show an issue.
        - `MUTED`: a `MUTED` hygiene action overrides the status, for 30 days.
        - `ACK`: an `ACK` hygiene action overrides the status, until the rule's detection logic changes and the rule has health data for the new version. Updates that only change the rule's name, message, tags, or notifications do not end an `ACK`.

    :param value: Must be one of ["UNSUPPORTED", "MONITORING", "NEEDS_ATTENTION", "MUTED", "ACK"].
    :type value: str
    """

    allowed_values = {
        "UNSUPPORTED",
        "MONITORING",
        "NEEDS_ATTENTION",
        "MUTED",
        "ACK",
    }
    UNSUPPORTED: ClassVar["SecurityMonitoringRuleHealthStatus"]
    MONITORING: ClassVar["SecurityMonitoringRuleHealthStatus"]
    NEEDS_ATTENTION: ClassVar["SecurityMonitoringRuleHealthStatus"]
    MUTED: ClassVar["SecurityMonitoringRuleHealthStatus"]
    ACK: ClassVar["SecurityMonitoringRuleHealthStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringRuleHealthStatus.UNSUPPORTED = SecurityMonitoringRuleHealthStatus("UNSUPPORTED")
SecurityMonitoringRuleHealthStatus.MONITORING = SecurityMonitoringRuleHealthStatus("MONITORING")
SecurityMonitoringRuleHealthStatus.NEEDS_ATTENTION = SecurityMonitoringRuleHealthStatus("NEEDS_ATTENTION")
SecurityMonitoringRuleHealthStatus.MUTED = SecurityMonitoringRuleHealthStatus("MUTED")
SecurityMonitoringRuleHealthStatus.ACK = SecurityMonitoringRuleHealthStatus("ACK")
