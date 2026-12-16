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
    from datadog_api_client.v2.model.team_routing_rules_request_rule import TeamRoutingRulesRequestRule
    from datadog_api_client.v2.model.routing_rule_transformation import RoutingRuleTransformation
    from datadog_api_client.v2.model.routing_rule_add_tags_transformation import RoutingRuleAddTagsTransformation
    from datadog_api_client.v2.model.routing_rule_lowercase_transformation import RoutingRuleLowercaseTransformation
    from datadog_api_client.v2.model.routing_rule_uppercase_transformation import RoutingRuleUppercaseTransformation
    from datadog_api_client.v2.model.routing_rule_prepend_transformation import RoutingRulePrependTransformation
    from datadog_api_client.v2.model.routing_rule_replace_transformation import RoutingRuleReplaceTransformation
    from datadog_api_client.v2.model.routing_rule_append_transformation import RoutingRuleAppendTransformation


class TeamRoutingRulesRequestDataAttributes(ModelNormal):
    validations = {
        "transformations": {
            "max_items": 5,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.team_routing_rules_request_rule import TeamRoutingRulesRequestRule
        from datadog_api_client.v2.model.routing_rule_transformation import RoutingRuleTransformation

        return {
            "rules": ([TeamRoutingRulesRequestRule],),
            "transformations": ([RoutingRuleTransformation],),
        }

    attribute_map = {
        "rules": "rules",
        "transformations": "transformations",
    }

    def __init__(
        self_,
        rules: Union[List[TeamRoutingRulesRequestRule], UnsetType] = unset,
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
        **kwargs,
    ):
        """
        Represents the attributes of a request to update or create team routing rules.

        :param rules: A list of routing rule items that define how incoming Pages should be handled.
        :type rules: [TeamRoutingRulesRequestRule], optional

        :param transformations: Transformations to apply to every Page routed to this team. These transformations are part of the entry-point rule, which runs before the configured routing rules, and are limited to five per rule.
        :type transformations: [RoutingRuleTransformation], optional
        """
        if rules is not unset:
            kwargs["rules"] = rules
        if transformations is not unset:
            kwargs["transformations"] = transformations
        super().__init__(kwargs)
