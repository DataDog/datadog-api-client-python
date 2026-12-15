# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_aggregation import (
        FindingNotificationRuleAggregation,
    )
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


class PreviewFindingNotificationRuleAttributes(ModelNormal):
    validations = {
        "name": {
            "max_length": 500,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_aggregation import (
            FindingNotificationRuleAggregation,
        )
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_routing import (
            FindingNotificationRuleRouting,
        )
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_scope import (
            FindingNotificationRuleScope,
        )

        return {
            "aggregation": (FindingNotificationRuleAggregation,),
            "name": (str,),
            "routing": (FindingNotificationRuleRouting,),
            "rule": (FindingNotificationRuleScope,),
        }

    attribute_map = {
        "aggregation": "aggregation",
        "name": "name",
        "routing": "routing",
        "rule": "rule",
    }

    def __init__(
        self_,
        aggregation: FindingNotificationRuleAggregation,
        routing: Union[
            FindingNotificationRuleRouting, FindingNotificationRuleManualRouting, FindingNotificationRuleDynamicRouting
        ],
        rule: FindingNotificationRuleScope,
        name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes of the notification rule preview request.

        :param aggregation: How the rule groups notifications. When the window is not ``0`` , all new findings within the window are sent as one notification.
        :type aggregation: FindingNotificationRuleAggregation

        :param name: The name used for the test notification. When omitted or blank, a name is generated.
        :type name: str, optional

        :param routing: The routing configuration for the notification rule: either manual routing with the targets to notify, or dynamic routing with a fallback target.
        :type routing: FindingNotificationRuleRouting

        :param rule: The findings the rule sends notifications for, by finding types and an optional search query.
        :type rule: FindingNotificationRuleScope
        """
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)

        self_.aggregation = aggregation
        self_.routing = routing
        self_.rule = rule
