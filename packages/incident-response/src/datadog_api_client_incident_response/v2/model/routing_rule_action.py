# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class RoutingRuleAction(ModelComposed):
    def __init__(self, **kwargs):
        """
        Defines an action that is executed when a routing rule matches certain criteria.

        :param channel: The channel ID.
        :type channel: str

        :param customizable_content: Options that customize the content of the Slack message sent for a Page.
        :type customizable_content: SendSlackMessageActionCustomizableContent, optional

        :param type: Indicates that the action is a send Slack message action.
        :type type: SendSlackMessageActionType

        :param workspace: The workspace ID.
        :type workspace: str

        :param team: The team ID.
        :type team: str

        :param tenant: The tenant ID.
        :type tenant: str

        :param handle: The handle of the Workflow Automation to trigger.
        :type handle: str

        :param ack_timeout_minutes: The number of minutes before an acknowledged Page is re-triggered.
        :type ack_timeout_minutes: int, optional

        :param policy_id: The ID of the escalation policy to route to.
        :type policy_id: str

        :param support_hours: Support hours during which the escalation policy will be executed. Outside of these hours, the escalation policy will be on hold and triggered once the next support hours window starts. This is mutually exclusive with the top-level `time_restriction` field on the routing rule.
        :type support_hours: RoutingRuleEscalationPolicyActionSupportHours, optional

        :param urgency: Specifies the level of urgency for a routing rule (low, high, or dynamic).
        :type urgency: Urgency, optional

        :param destination_team_id: The ID of the team to reroute the Page to.
        :type destination_team_id: UUID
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
        from datadog_api_client_incident_response.v2.model.send_slack_message_action import SendSlackMessageAction
        from datadog_api_client_incident_response.v2.model.send_teams_message_action import SendTeamsMessageAction
        from datadog_api_client_incident_response.v2.model.trigger_workflow_automation_action import (
            TriggerWorkflowAutomationAction,
        )
        from datadog_api_client_incident_response.v2.model.routing_rule_escalation_policy_action import (
            RoutingRuleEscalationPolicyAction,
        )
        from datadog_api_client_incident_response.v2.model.routing_rule_reroute_to_team_action import (
            RoutingRuleRerouteToTeamAction,
        )

        return {
            "oneOf": [
                SendSlackMessageAction,
                SendTeamsMessageAction,
                TriggerWorkflowAutomationAction,
                RoutingRuleEscalationPolicyAction,
                RoutingRuleRerouteToTeamAction,
            ],
        }
