# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_aggregation import (
        FindingNotificationRuleAggregation,
    )
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_user import FindingNotificationRuleUser
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_routing import (
        FindingNotificationRuleRouting,
    )
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_scope import (
        FindingNotificationRuleScope,
    )
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_manual_routing import (
        FindingNotificationRuleManualRouting,
    )
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_dynamic_routing import (
        FindingNotificationRuleDynamicRouting,
    )


class FindingNotificationRuleAttributes(ModelNormal):
    validations = {
        "name": {
            "max_length": 500,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_aggregation import (
            FindingNotificationRuleAggregation,
        )
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_user import (
            FindingNotificationRuleUser,
        )
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_routing import (
            FindingNotificationRuleRouting,
        )
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_scope import (
            FindingNotificationRuleScope,
        )

        return {
            "aggregation": (FindingNotificationRuleAggregation,),
            "created_at": (int,),
            "created_by": (FindingNotificationRuleUser,),
            "enabled": (bool,),
            "modified_at": (int,),
            "modified_by": (FindingNotificationRuleUser,),
            "name": (str,),
            "routing": (FindingNotificationRuleRouting,),
            "rule": (FindingNotificationRuleScope,),
        }

    attribute_map = {
        "aggregation": "aggregation",
        "created_at": "created_at",
        "created_by": "created_by",
        "enabled": "enabled",
        "modified_at": "modified_at",
        "modified_by": "modified_by",
        "name": "name",
        "routing": "routing",
        "rule": "rule",
    }

    def __init__(
        self_,
        aggregation: FindingNotificationRuleAggregation,
        created_at: int,
        created_by: FindingNotificationRuleUser,
        enabled: bool,
        modified_at: int,
        modified_by: FindingNotificationRuleUser,
        name: str,
        routing: Union[
            FindingNotificationRuleRouting, FindingNotificationRuleManualRouting, FindingNotificationRuleDynamicRouting
        ],
        rule: FindingNotificationRuleScope,
        **kwargs,
    ):
        """
        The attributes of the notification rule.

        :param aggregation: How the rule groups notifications. When the window is not ``0`` , all new findings within the window are sent as one notification.
        :type aggregation: FindingNotificationRuleAggregation

        :param created_at: The Unix timestamp in milliseconds (UTC) when the notification rule was created.
        :type created_at: int

        :param created_by: The user who created or last modified the notification rule.
        :type created_by: FindingNotificationRuleUser

        :param enabled: Whether the notification rule is enabled. When ``false`` , the rule doesn't generate notifications.
        :type enabled: bool

        :param modified_at: The Unix timestamp in milliseconds (UTC) when the notification rule was last modified.
        :type modified_at: int

        :param modified_by: The user who created or last modified the notification rule.
        :type modified_by: FindingNotificationRuleUser

        :param name: The name of the notification rule.
        :type name: str

        :param routing: The routing configuration for the notification rule: either manual routing with the targets to notify, or dynamic routing with a fallback target.
        :type routing: FindingNotificationRuleRouting

        :param rule: The findings the rule sends notifications for, by finding types and an optional search query.
        :type rule: FindingNotificationRuleScope
        """
        super().__init__(kwargs)

        self_.aggregation = aggregation
        self_.created_at = created_at
        self_.created_by = created_by
        self_.enabled = enabled
        self_.modified_at = modified_at
        self_.modified_by = modified_by
        self_.name = name
        self_.routing = routing
        self_.rule = rule
