# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_monitoring_scheduled_rule_failure_reason import (
        SecurityMonitoringScheduledRuleFailureReason,
    )


class SecurityMonitoringScheduledRuleLastFailure(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_scheduled_rule_failure_reason import (
            SecurityMonitoringScheduledRuleFailureReason,
        )

        return {
            "failed_at": (int,),
            "failure_reason": (SecurityMonitoringScheduledRuleFailureReason,),
            "hint": (str,),
        }

    attribute_map = {
        "failed_at": "failedAt",
        "failure_reason": "failureReason",
        "hint": "hint",
    }

    def __init__(
        self_, failed_at: int, failure_reason: SecurityMonitoringScheduledRuleFailureReason, hint: str, **kwargs
    ):
        """
        The most recent execution failure on the current compatible version.

        :param failed_at: The time of the failure, in milliseconds since the Unix epoch.
        :type failed_at: int

        :param failure_reason: The failure category. ``rule_configuration`` means the rule, or the dataset it references, can't run as written. ``query_result_too_large`` means the query result is too large. ``internal_error`` means an internal error occurred, usually temporary. ``unknown`` means the failure details are unavailable, for example because they aged out of the history.
        :type failure_reason: SecurityMonitoringScheduledRuleFailureReason

        :param hint: A message about the failure.
        :type hint: str
        """
        super().__init__(kwargs)

        self_.failed_at = failed_at
        self_.failure_reason = failure_reason
        self_.hint = hint
