# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_routing_mode import (
        FindingNotificationRuleRoutingMode,
    )


class FindingNotificationRuleDynamicRouting(ModelNormal):
    validations = {
        "fallback": {
            "max_length": 500,
            "min_length": 1,
        },
    }

    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_routing_mode import (
            FindingNotificationRuleRoutingMode,
        )

        return {
            "fallback": (str,),
            "mode": (FindingNotificationRuleRoutingMode,),
        }

    attribute_map = {
        "fallback": "fallback",
        "mode": "mode",
    }

    def __init__(self_, fallback: str, mode: FindingNotificationRuleRoutingMode, **kwargs):
        """
        Dynamic routing: notifications are sent to the Slack or Microsoft Teams channel of the team attached to the finding through its ``team`` tag; the team's other targets are not used. When the finding has no single ``team`` tag, or the team has no such channel, the fallback target is notified instead. See `Dynamic routing <https://docs.datadoghq.com/security/notifications/rules/#dynamic-routing>`_ for how teams configure their channels. The aggregation window must be ``0`` with dynamic routing.

        :param fallback: The target notified when the finding cannot be routed to a team. It accepts the same target types as ``targets``. Case, incident, Jira, and Linear targets are not supported. Webhook targets are not available to organizations with HIPAA security restrictions enabled: the request returns 403. Datadog can lift the restriction on request.
        :type fallback: str

        :param mode: The routing mode for the notification rule: ``manual`` sends notifications to the configured targets, ``dynamic`` sends them to the team attached to the finding.
        :type mode: FindingNotificationRuleRoutingMode
        """
        super().__init__(kwargs)

        self_.fallback = fallback
        self_.mode = mode
