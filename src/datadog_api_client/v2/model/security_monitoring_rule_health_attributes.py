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
    from datadog_api_client.v2.model.security_monitoring_rule_health_field_presence import (
        SecurityMonitoringRuleHealthFieldPresence,
    )
    from datadog_api_client.v2.model.security_monitoring_rule_health_status import SecurityMonitoringRuleHealthStatus


class SecurityMonitoringRuleHealthAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_rule_health_field_presence import (
            SecurityMonitoringRuleHealthFieldPresence,
        )
        from datadog_api_client.v2.model.security_monitoring_rule_health_status import (
            SecurityMonitoringRuleHealthStatus,
        )

        return {
            "action_note": (str, none_type),
            "field_presence": ([SecurityMonitoringRuleHealthFieldPresence],),
            "last_evaluated_at": (int,),
            "rule_compatible_version": (int,),
            "rule_id": (str,),
            "status": (SecurityMonitoringRuleHealthStatus,),
        }

    attribute_map = {
        "action_note": "actionNote",
        "field_presence": "fieldPresence",
        "last_evaluated_at": "lastEvaluatedAt",
        "rule_compatible_version": "ruleCompatibleVersion",
        "rule_id": "ruleId",
        "status": "status",
    }

    def __init__(
        self_,
        action_note: Union[str, none_type],
        field_presence: List[SecurityMonitoringRuleHealthFieldPresence],
        last_evaluated_at: int,
        rule_compatible_version: int,
        rule_id: str,
        status: SecurityMonitoringRuleHealthStatus,
        **kwargs,
    ):
        """
        Attributes of the health detail of a rule.

        :param action_note: The note of the hygiene action that overrides the status, or ``null`` if no action overrides it.
        :type action_note: str, none_type

        :param field_presence: The presence of each field the rule's queries rely on.
        :type field_presence: [SecurityMonitoringRuleHealthFieldPresence]

        :param last_evaluated_at: The time the rule health was last evaluated, as a Unix timestamp in milliseconds.
        :type last_evaluated_at: int

        :param rule_compatible_version: The detection rule's compatible version that the health data was computed for: the version of
            the rule at which its detection logic last changed. Updates that only change the rule's name,
            message, tags, or notifications do not change this value.
        :type rule_compatible_version: int

        :param rule_id: The ID of the detection rule.
        :type rule_id: str

        :param status: The health status of a rule.

            * ``UNSUPPORTED`` : the rule has no health data.
            * ``MONITORING`` : no issue was found with the fields the rule relies on.
            * ``NEEDS_ATTENTION`` : one or more fields the rule relies on show an issue.
            * ``MUTED`` : a ``MUTED`` hygiene action overrides the status, for 30 days.
            * ``ACK`` : an ``ACK`` hygiene action overrides the status, until the rule's detection logic changes and the rule has health data for the new version. Updates that only change the rule's name, message, tags, or notifications do not end an ``ACK``.
        :type status: SecurityMonitoringRuleHealthStatus
        """
        super().__init__(kwargs)

        self_.action_note = action_note
        self_.field_presence = field_presence
        self_.last_evaluated_at = last_evaluated_at
        self_.rule_compatible_version = rule_compatible_version
        self_.rule_id = rule_id
        self_.status = status
