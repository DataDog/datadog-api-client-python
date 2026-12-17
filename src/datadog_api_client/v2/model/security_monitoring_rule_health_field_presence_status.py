# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringRuleHealthFieldPresenceStatus(ModelSimple):
    """
    The presence status of a field.
        - `MONITORING`: no issue was found with the field.
        - `DRIFTING`: the field's log volume drifted from its baseline.
        - `TRAILING_SILENCE`: the field stopped appearing in recent logs.
        - `NO_MATCHES`: the field did not appear in any log of the period.
        - `UNSUPPORTED`: the field has no presence data.

    :param value: Must be one of ["MONITORING", "DRIFTING", "TRAILING_SILENCE", "NO_MATCHES", "UNSUPPORTED"].
    :type value: str
    """

    allowed_values = {
        "MONITORING",
        "DRIFTING",
        "TRAILING_SILENCE",
        "NO_MATCHES",
        "UNSUPPORTED",
    }
    MONITORING: ClassVar["SecurityMonitoringRuleHealthFieldPresenceStatus"]
    DRIFTING: ClassVar["SecurityMonitoringRuleHealthFieldPresenceStatus"]
    TRAILING_SILENCE: ClassVar["SecurityMonitoringRuleHealthFieldPresenceStatus"]
    NO_MATCHES: ClassVar["SecurityMonitoringRuleHealthFieldPresenceStatus"]
    UNSUPPORTED: ClassVar["SecurityMonitoringRuleHealthFieldPresenceStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringRuleHealthFieldPresenceStatus.MONITORING = SecurityMonitoringRuleHealthFieldPresenceStatus(
    "MONITORING"
)
SecurityMonitoringRuleHealthFieldPresenceStatus.DRIFTING = SecurityMonitoringRuleHealthFieldPresenceStatus("DRIFTING")
SecurityMonitoringRuleHealthFieldPresenceStatus.TRAILING_SILENCE = SecurityMonitoringRuleHealthFieldPresenceStatus(
    "TRAILING_SILENCE"
)
SecurityMonitoringRuleHealthFieldPresenceStatus.NO_MATCHES = SecurityMonitoringRuleHealthFieldPresenceStatus(
    "NO_MATCHES"
)
SecurityMonitoringRuleHealthFieldPresenceStatus.UNSUPPORTED = SecurityMonitoringRuleHealthFieldPresenceStatus(
    "UNSUPPORTED"
)
