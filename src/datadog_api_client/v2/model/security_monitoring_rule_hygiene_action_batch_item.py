# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_type import (
        SecurityMonitoringRuleHygieneActionType,
    )


class SecurityMonitoringRuleHygieneActionBatchItem(ModelNormal):
    validations = {
        "note": {
            "max_length": 1000,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_type import (
            SecurityMonitoringRuleHygieneActionType,
        )

        return {
            "action": (SecurityMonitoringRuleHygieneActionType,),
            "note": (str,),
            "rule_id": (str,),
        }

    attribute_map = {
        "action": "action",
        "note": "note",
        "rule_id": "ruleId",
    }

    def __init__(
        self_,
        action: SecurityMonitoringRuleHygieneActionType,
        rule_id: str,
        note: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        A hygiene action to record on a rule.

        :param action: A hygiene action on a rule.

            * ``MUTED`` : overrides the rule's health status for 30 days.
            * ``ACK`` : overrides the rule's health status until the rule's detection logic changes and the rule has health data for the new version. Updates that only change the rule's name, message, tags, or notifications do not end an ``ACK``.
            * ``NO_ACTION`` : clears any previous override.
        :type action: SecurityMonitoringRuleHygieneActionType

        :param note: A note explaining the action.
        :type note: str, optional

        :param rule_id: The ID of the detection rule.
        :type rule_id: str
        """
        if note is not unset:
            kwargs["note"] = note
        super().__init__(kwargs)

        self_.action = action
        self_.rule_id = rule_id
