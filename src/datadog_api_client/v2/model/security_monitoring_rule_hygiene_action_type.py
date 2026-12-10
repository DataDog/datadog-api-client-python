# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringRuleHygieneActionType(ModelSimple):
    """
    A hygiene action on a rule.
        - `MUTED`: overrides the rule's health status for 30 days.
        - `ACK`: overrides the rule's health status until the rule's detection logic changes and the rule has health data for the new version. Updates that only change the rule's name, message, tags, or notifications do not end an `ACK`.
        - `NO_ACTION`: clears any previous override.

    :param value: Must be one of ["MUTED", "ACK", "NO_ACTION"].
    :type value: str
    """

    allowed_values = {
        "MUTED",
        "ACK",
        "NO_ACTION",
    }
    MUTED: ClassVar["SecurityMonitoringRuleHygieneActionType"]
    ACK: ClassVar["SecurityMonitoringRuleHygieneActionType"]
    NO_ACTION: ClassVar["SecurityMonitoringRuleHygieneActionType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringRuleHygieneActionType.MUTED = SecurityMonitoringRuleHygieneActionType("MUTED")
SecurityMonitoringRuleHygieneActionType.ACK = SecurityMonitoringRuleHygieneActionType("ACK")
SecurityMonitoringRuleHygieneActionType.NO_ACTION = SecurityMonitoringRuleHygieneActionType("NO_ACTION")
