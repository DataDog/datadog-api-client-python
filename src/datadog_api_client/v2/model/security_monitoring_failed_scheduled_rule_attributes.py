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
    from datadog_api_client.v2.model.security_monitoring_scheduled_rule_last_failure import (
        SecurityMonitoringScheduledRuleLastFailure,
    )


class SecurityMonitoringFailedScheduledRuleAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_scheduled_rule_last_failure import (
            SecurityMonitoringScheduledRuleLastFailure,
        )

        return {
            "last_failed_execution": (SecurityMonitoringScheduledRuleLastFailure,),
            "name": (str,),
        }

    attribute_map = {
        "last_failed_execution": "lastFailedExecution",
        "name": "name",
    }

    def __init__(self_, last_failed_execution: SecurityMonitoringScheduledRuleLastFailure, name: str, **kwargs):
        """
        Details about the failing rule.

        :param last_failed_execution: The most recent execution failure on the current compatible version.
        :type last_failed_execution: SecurityMonitoringScheduledRuleLastFailure

        :param name: The rule name.
        :type name: str
        """
        super().__init__(kwargs)

        self_.last_failed_execution = last_failed_execution
        self_.name = name
