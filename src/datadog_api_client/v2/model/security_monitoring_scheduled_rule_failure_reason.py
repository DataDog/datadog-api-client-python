# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringScheduledRuleFailureReason(ModelSimple):
    """
    The failure category. `rule_configuration` means the rule, or the dataset it references, can't run as written. `query_result_too_large` means the query result is too large. `internal_error` means an internal error occurred, usually temporary. `unknown` means the failure details are unavailable, for example because they aged out of the history.

    :param value: Must be one of ["rule_configuration", "query_result_too_large", "internal_error", "unknown"].
    :type value: str
    """

    allowed_values = {
        "rule_configuration",
        "query_result_too_large",
        "internal_error",
        "unknown",
    }
    RULE_CONFIGURATION: ClassVar["SecurityMonitoringScheduledRuleFailureReason"]
    QUERY_RESULT_TOO_LARGE: ClassVar["SecurityMonitoringScheduledRuleFailureReason"]
    INTERNAL_ERROR: ClassVar["SecurityMonitoringScheduledRuleFailureReason"]
    UNKNOWN: ClassVar["SecurityMonitoringScheduledRuleFailureReason"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringScheduledRuleFailureReason.RULE_CONFIGURATION = SecurityMonitoringScheduledRuleFailureReason(
    "rule_configuration"
)
SecurityMonitoringScheduledRuleFailureReason.QUERY_RESULT_TOO_LARGE = SecurityMonitoringScheduledRuleFailureReason(
    "query_result_too_large"
)
SecurityMonitoringScheduledRuleFailureReason.INTERNAL_ERROR = SecurityMonitoringScheduledRuleFailureReason(
    "internal_error"
)
SecurityMonitoringScheduledRuleFailureReason.UNKNOWN = SecurityMonitoringScheduledRuleFailureReason("unknown")
