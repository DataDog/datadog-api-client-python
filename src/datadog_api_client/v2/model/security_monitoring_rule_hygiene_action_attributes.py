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


class SecurityMonitoringRuleHygieneActionAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_type import (
            SecurityMonitoringRuleHygieneActionType,
        )

        return {
            "action": (SecurityMonitoringRuleHygieneActionType,),
            "action_author_id": (str,),
            "action_id": (str,),
            "applies_to_rule_compatible_version": (int,),
            "created_at": (int,),
            "note": (str,),
        }

    attribute_map = {
        "action": "action",
        "action_author_id": "actionAuthorId",
        "action_id": "actionId",
        "applies_to_rule_compatible_version": "appliesToRuleCompatibleVersion",
        "created_at": "createdAt",
        "note": "note",
    }

    def __init__(
        self_,
        action: SecurityMonitoringRuleHygieneActionType,
        applies_to_rule_compatible_version: int,
        note: str,
        action_author_id: Union[str, UnsetType] = unset,
        action_id: Union[str, UnsetType] = unset,
        created_at: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of the hygiene action of a rule.

        :param action: A hygiene action on a rule.

            * ``MUTED`` : overrides the rule's health status for 30 days.
            * ``ACK`` : overrides the rule's health status until the rule's detection logic changes and the rule has health data for the new version. Updates that only change the rule's name, message, tags, or notifications do not end an ``ACK``.
            * ``NO_ACTION`` : clears any previous override.
        :type action: SecurityMonitoringRuleHygieneActionType

        :param action_author_id: The ID of the user who recorded the action. Not present when the rule has no recorded action.
        :type action_author_id: str, optional

        :param action_id: The ID of the recorded action. Not present when the rule has no recorded action.
        :type action_id: str, optional

        :param applies_to_rule_compatible_version: The rule compatible version of the rule when the action was recorded.
        :type applies_to_rule_compatible_version: int

        :param created_at: The time the action was recorded, as a Unix timestamp in milliseconds. Not present when the rule has no recorded action.
        :type created_at: int, optional

        :param note: The note explaining the action. Empty when no note was given.
        :type note: str
        """
        if action_author_id is not unset:
            kwargs["action_author_id"] = action_author_id
        if action_id is not unset:
            kwargs["action_id"] = action_id
        if created_at is not unset:
            kwargs["created_at"] = created_at
        super().__init__(kwargs)

        self_.action = action
        self_.applies_to_rule_compatible_version = applies_to_rule_compatible_version
        self_.note = note
