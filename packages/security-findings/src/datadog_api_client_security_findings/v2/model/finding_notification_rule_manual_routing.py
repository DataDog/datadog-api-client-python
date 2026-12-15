# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_routing_mode import (
        FindingNotificationRuleRoutingMode,
    )


class FindingNotificationRuleManualRouting(ModelNormal):
    validations = {
        "targets": {
            "max_items": 20,
            "min_items": 1,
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
            "mode": (FindingNotificationRuleRoutingMode,),
            "targets": ([str],),
        }

    attribute_map = {
        "mode": "mode",
        "targets": "targets",
    }

    def __init__(self_, mode: FindingNotificationRuleRoutingMode, targets: List[str], **kwargs):
        """
        Manual routing: notifications are sent to the configured targets.

        :param mode: The routing mode for the notification rule: ``manual`` sends notifications to the configured targets, ``dynamic`` sends them to the team attached to the finding.
        :type mode: FindingNotificationRuleRoutingMode

        :param targets: The targets to notify when the routing mode is ``manual``. Target types include email addresses, Slack channels, and PagerDuty services. Targets that rely on an integration only receive notifications when it is set up. Case, incident, Jira, and Linear targets are not supported; to create tickets automatically, use ``CreateSecurityFindingsAutomationTicketCreationRule``. Workflow targets are not allowed when the aggregation window is not ``0``. Webhook targets are not available to organizations with HIPAA security restrictions enabled: the request returns 403. Datadog can lift the restriction on request. Required when the mode is ``manual`` , not allowed when the mode is ``dynamic``.
        :type targets: [str]
        """
        super().__init__(kwargs)

        self_.mode = mode
        self_.targets = targets
