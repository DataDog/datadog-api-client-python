# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class FindingNotificationRuleRouting(ModelComposed):
    def __init__(self, **kwargs):
        """
        The routing configuration for the notification rule: either manual routing with the targets to notify, or dynamic routing with a fallback target.

        :param mode: The routing mode for the notification rule: `manual` sends notifications to the configured targets, `dynamic` sends them to the team attached to the finding.
        :type mode: FindingNotificationRuleRoutingMode

        :param targets: The targets to notify when the routing mode is `manual`. Target types include email addresses, Slack channels, and PagerDuty services. Targets that rely on an integration only receive notifications when it is set up. Case, incident, Jira, and Linear targets are not supported; to create tickets automatically, use `CreateSecurityFindingsAutomationTicketCreationRule`. Workflow targets are not allowed when the aggregation window is not `0`. Webhook targets are not available to organizations with HIPAA security restrictions enabled: the request returns 403. Datadog can lift the restriction on request. Required when the mode is `manual`, not allowed when the mode is `dynamic`.
        :type targets: [str]

        :param fallback: The target notified when the finding cannot be routed to a team. It accepts the same target types as `targets`. Case, incident, Jira, and Linear targets are not supported. Webhook targets are not available to organizations with HIPAA security restrictions enabled: the request returns 403. Datadog can lift the restriction on request.
        :type fallback: str
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_manual_routing import (
            FindingNotificationRuleManualRouting,
        )
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_dynamic_routing import (
            FindingNotificationRuleDynamicRouting,
        )

        return {
            "oneOf": [
                FindingNotificationRuleManualRouting,
                FindingNotificationRuleDynamicRouting,
            ],
        }
