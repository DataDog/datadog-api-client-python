# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.routing_rule_action import RoutingRuleAction
    from datadog_api_client.v2.model.time_restrictions import TimeRestrictions
    from datadog_api_client.v2.model.routing_rule_transformation import RoutingRuleTransformation
    from datadog_api_client.v2.model.urgency import Urgency
    from datadog_api_client.v2.model.send_slack_message_action import SendSlackMessageAction
    from datadog_api_client.v2.model.send_teams_message_action import SendTeamsMessageAction
    from datadog_api_client.v2.model.trigger_workflow_automation_action import TriggerWorkflowAutomationAction
    from datadog_api_client.v2.model.routing_rule_escalation_policy_action import RoutingRuleEscalationPolicyAction
    from datadog_api_client.v2.model.routing_rule_reroute_to_team_action import RoutingRuleRerouteToTeamAction
    from datadog_api_client.v2.model.routing_rule_add_tags_transformation import RoutingRuleAddTagsTransformation
    from datadog_api_client.v2.model.routing_rule_lowercase_transformation import RoutingRuleLowercaseTransformation
    from datadog_api_client.v2.model.routing_rule_uppercase_transformation import RoutingRuleUppercaseTransformation
    from datadog_api_client.v2.model.routing_rule_prepend_transformation import RoutingRulePrependTransformation
    from datadog_api_client.v2.model.routing_rule_replace_transformation import RoutingRuleReplaceTransformation
    from datadog_api_client.v2.model.routing_rule_append_transformation import RoutingRuleAppendTransformation


class TeamRoutingRulesRequestRule(ModelNormal):
    validations = {
        "transformations": {
            "max_items": 5,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.routing_rule_action import RoutingRuleAction
        from datadog_api_client.v2.model.time_restrictions import TimeRestrictions
        from datadog_api_client.v2.model.routing_rule_transformation import RoutingRuleTransformation
        from datadog_api_client.v2.model.urgency import Urgency

        return {
            "actions": ([RoutingRuleAction],),
            "id": (str,),
            "policy_id": (str,),
            "query": (str,),
            "time_restriction": (TimeRestrictions,),
            "transformations": ([RoutingRuleTransformation],),
            "urgency": (Urgency,),
        }

    attribute_map = {
        "actions": "actions",
        "id": "id",
        "policy_id": "policy_id",
        "query": "query",
        "time_restriction": "time_restriction",
        "transformations": "transformations",
        "urgency": "urgency",
    }

    def __init__(
        self_,
        actions: Union[
            List[
                Union[
                    RoutingRuleAction,
                    SendSlackMessageAction,
                    SendTeamsMessageAction,
                    TriggerWorkflowAutomationAction,
                    RoutingRuleEscalationPolicyAction,
                    RoutingRuleRerouteToTeamAction,
                ]
            ],
            UnsetType,
        ] = unset,
        id: Union[str, UnsetType] = unset,
        policy_id: Union[str, UnsetType] = unset,
        query: Union[str, UnsetType] = unset,
        time_restriction: Union[TimeRestrictions, UnsetType] = unset,
        transformations: Union[
            List[
                Union[
                    RoutingRuleTransformation,
                    RoutingRuleAddTagsTransformation,
                    RoutingRuleLowercaseTransformation,
                    RoutingRuleUppercaseTransformation,
                    RoutingRulePrependTransformation,
                    RoutingRuleReplaceTransformation,
                    RoutingRuleAppendTransformation,
                ]
            ],
            UnsetType,
        ] = unset,
        urgency: Union[Urgency, UnsetType] = unset,
        **kwargs,
    ):
        """
        Defines an individual routing rule item that contains the rule data for the request.

        :param actions: Specifies the list of actions to perform when the routing rule is matched.
        :type actions: [RoutingRuleAction], optional

        :param id: Specifies the unique identifier of an existing routing rule to update.
            If omitted, a new routing rule is created.
        :type id: str, optional

        :param policy_id: Identifies the policy to be applied when this routing rule matches.
        :type policy_id: str, optional

        :param query: Defines the query or condition that triggers this routing rule.
        :type query: str, optional

        :param time_restriction: Time windows during which the routing rule can match, expressed as local days and times in ``time_zone``. Outside these windows, the rule does not match and routing continues to subsequent rules; the Page is not held by this restriction. This is mutually exclusive with the action-level ``support_hours`` field.
        :type time_restriction: TimeRestrictions, optional

        :param transformations: Transformations to apply when this routing rule matches. A rule can include up to five transformations.
        :type transformations: [RoutingRuleTransformation], optional

        :param urgency: Specifies the level of urgency for a routing rule (low, high, or dynamic).
        :type urgency: Urgency, optional
        """
        if actions is not unset:
            kwargs["actions"] = actions
        if id is not unset:
            kwargs["id"] = id
        if policy_id is not unset:
            kwargs["policy_id"] = policy_id
        if query is not unset:
            kwargs["query"] = query
        if time_restriction is not unset:
            kwargs["time_restriction"] = time_restriction
        if transformations is not unset:
            kwargs["transformations"] = transformations
        if urgency is not unset:
            kwargs["urgency"] = urgency
        super().__init__(kwargs)
