# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_monitoring_scheduled_rule_execution_count import (
        SecurityMonitoringScheduledRuleExecutionCount,
    )
    from datadog_api_client.v2.model.security_monitoring_scheduled_rule_failed_execution import (
        SecurityMonitoringScheduledRuleFailedExecution,
    )
    from datadog_api_client.v2.model.security_monitoring_scheduled_rule_last_status import (
        SecurityMonitoringScheduledRuleLastStatus,
    )


class SecurityMonitoringScheduledRuleExecutionsAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_scheduled_rule_execution_count import (
            SecurityMonitoringScheduledRuleExecutionCount,
        )
        from datadog_api_client.v2.model.security_monitoring_scheduled_rule_failed_execution import (
            SecurityMonitoringScheduledRuleFailedExecution,
        )
        from datadog_api_client.v2.model.security_monitoring_scheduled_rule_last_status import (
            SecurityMonitoringScheduledRuleLastStatus,
        )

        return {
            "current_rule_compatible_version": (int,),
            "execution_count": (SecurityMonitoringScheduledRuleExecutionCount,),
            "failed_executions": ([SecurityMonitoringScheduledRuleFailedExecution],),
            "last_execution_at": (int, none_type),
            "last_status": (SecurityMonitoringScheduledRuleLastStatus,),
            "last_succeeded_at": (int, none_type),
        }

    attribute_map = {
        "current_rule_compatible_version": "currentRuleCompatibleVersion",
        "execution_count": "executionCount",
        "failed_executions": "failedExecutions",
        "last_execution_at": "lastExecutionAt",
        "last_status": "lastStatus",
        "last_succeeded_at": "lastSucceededAt",
    }

    def __init__(
        self_,
        current_rule_compatible_version: int,
        execution_count: SecurityMonitoringScheduledRuleExecutionCount,
        failed_executions: List[SecurityMonitoringScheduledRuleFailedExecution],
        last_execution_at: Union[int, none_type],
        last_status: Union[SecurityMonitoringScheduledRuleLastStatus, none_type],
        last_succeeded_at: Union[int, none_type],
        **kwargs,
    ):
        """
        Execution details for the scheduled rule.

        :param current_rule_compatible_version: The current compatible version of the rule, as returned in ``compatibleVersion`` by ``GET /api/v2/security_monitoring/rules/{rule_id}``. Updates that only change the name, message, tags, or notifications do not change this value.
        :type current_rule_compatible_version: int

        :param execution_count: Recorded execution outcomes on the current compatible version for today and the previous 13 UTC dates.
        :type execution_count: SecurityMonitoringScheduledRuleExecutionCount

        :param failed_executions: Up to 100 failures across compatible versions, newest first. Empty if no failure history is available.
        :type failed_executions: [SecurityMonitoringScheduledRuleFailedExecution]

        :param last_execution_at: The time of the most recent completed execution on the current compatible version, in milliseconds since the Unix epoch. Null if none is recorded.
        :type last_execution_at: int, none_type

        :param last_status: The most recent completed execution's status on the current compatible version. Null if no execution is recorded for that version.
        :type last_status: SecurityMonitoringScheduledRuleLastStatus, none_type

        :param last_succeeded_at: The time of the most recent execution recorded as successful on the current compatible version, in milliseconds since the Unix epoch. Null if none is recorded.
        :type last_succeeded_at: int, none_type
        """
        super().__init__(kwargs)

        self_.current_rule_compatible_version = current_rule_compatible_version
        self_.execution_count = execution_count
        self_.failed_executions = failed_executions
        self_.last_execution_at = last_execution_at
        self_.last_status = last_status
        self_.last_succeeded_at = last_succeeded_at
