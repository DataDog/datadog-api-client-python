# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class RuleResponseIncludedItem(ModelComposed):
    def __init__(self, **kwargs):
        """
        A resource related to a rule.

        :param attributes: Attributes of a scorecard.
        :type attributes: RuleIncludedScorecardAttributes, optional

        :param id: The unique ID of the scorecard.
        :type id: str

        :param type: The JSON:API type for scorecard.
        :type type: ScorecardType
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
        from datadog_api_client.v2.model.rule_included_scorecard import RuleIncludedScorecard
        from datadog_api_client.v2.model.scorecard_included_policy_scope import ScorecardIncludedPolicyScope
        from datadog_api_client.v2.model.rule_included_policy_scope_diagnostics import (
            RuleIncludedPolicyScopeDiagnostics,
        )
        from datadog_api_client.v2.model.rule_included_entity_scope import RuleIncludedEntityScope
        from datadog_api_client.v2.model.rule_included_template import RuleIncludedTemplate
        from datadog_api_client.v2.model.rule_included_execution_state import RuleIncludedExecutionState

        return {
            "oneOf": [
                RuleIncludedScorecard,
                ScorecardIncludedPolicyScope,
                RuleIncludedPolicyScopeDiagnostics,
                RuleIncludedEntityScope,
                RuleIncludedTemplate,
                RuleIncludedExecutionState,
            ],
        }
