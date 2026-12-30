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
    from datadog_api_client.v2.model.list_rules_response_data_item import ListRulesResponseDataItem
    from datadog_api_client.v2.model.rule_response_included_item import RuleResponseIncludedItem
    from datadog_api_client.v2.model.list_rules_response_links import ListRulesResponseLinks
    from datadog_api_client.v2.model.rule_included_scorecard import RuleIncludedScorecard
    from datadog_api_client.v2.model.scorecard_included_policy_scope import ScorecardIncludedPolicyScope
    from datadog_api_client.v2.model.rule_included_policy_scope_diagnostics import RuleIncludedPolicyScopeDiagnostics
    from datadog_api_client.v2.model.rule_included_entity_scope import RuleIncludedEntityScope
    from datadog_api_client.v2.model.rule_included_template import RuleIncludedTemplate
    from datadog_api_client.v2.model.rule_included_execution_state import RuleIncludedExecutionState


class ListRulesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.list_rules_response_data_item import ListRulesResponseDataItem
        from datadog_api_client.v2.model.rule_response_included_item import RuleResponseIncludedItem
        from datadog_api_client.v2.model.list_rules_response_links import ListRulesResponseLinks

        return {
            "data": ([ListRulesResponseDataItem],),
            "included": ([RuleResponseIncludedItem],),
            "links": (ListRulesResponseLinks,),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
        "links": "links",
    }

    def __init__(
        self_,
        data: Union[List[ListRulesResponseDataItem], UnsetType] = unset,
        included: Union[
            List[
                Union[
                    RuleResponseIncludedItem,
                    RuleIncludedScorecard,
                    ScorecardIncludedPolicyScope,
                    RuleIncludedPolicyScopeDiagnostics,
                    RuleIncludedEntityScope,
                    RuleIncludedTemplate,
                    RuleIncludedExecutionState,
                ]
            ],
            UnsetType,
        ] = unset,
        links: Union[ListRulesResponseLinks, UnsetType] = unset,
        **kwargs,
    ):
        """
        Scorecard rules response.

        :param data: Array of rule details.
        :type data: [ListRulesResponseDataItem], optional

        :param included: Resources related to the returned rules. On create and update, it holds the rule's ``policy_scope`` when the rule has one; a ``ddsql`` rule saved without a scope has none.
            On list, it holds the resources requested with ``include``.
        :type included: [RuleResponseIncludedItem], optional

        :param links: Links attributes.
        :type links: ListRulesResponseLinks, optional
        """
        if data is not unset:
            kwargs["data"] = data
        if included is not unset:
            kwargs["included"] = included
        if links is not unset:
            kwargs["links"] = links
        super().__init__(kwargs)
