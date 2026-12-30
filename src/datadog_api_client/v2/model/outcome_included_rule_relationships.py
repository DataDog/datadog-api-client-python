# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.outcome_included_rule_execution_state import OutcomeIncludedRuleExecutionState
    from datadog_api_client.v2.model.relationship_to_rule_data import RelationshipToRuleData


class OutcomeIncludedRuleRelationships(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.outcome_included_rule_execution_state import OutcomeIncludedRuleExecutionState
        from datadog_api_client.v2.model.relationship_to_rule_data import RelationshipToRuleData

        return {
            "execution_state": (OutcomeIncludedRuleExecutionState,),
            "scorecard": (RelationshipToRuleData,),
        }

    attribute_map = {
        "execution_state": "execution_state",
        "scorecard": "scorecard",
    }

    def __init__(
        self_,
        execution_state: Union[OutcomeIncludedRuleExecutionState, UnsetType] = unset,
        scorecard: Union[RelationshipToRuleData, UnsetType] = unset,
        **kwargs,
    ):
        """
        Resources related to the included rule.

        :param execution_state: The execution state of the rule, returned with ``include=rule,execution_state``. The resource is in ``included``.
        :type execution_state: OutcomeIncludedRuleExecutionState, optional

        :param scorecard: Relationship data for a rule.
        :type scorecard: RelationshipToRuleData, optional
        """
        if execution_state is not unset:
            kwargs["execution_state"] = execution_state
        if scorecard is not unset:
            kwargs["scorecard"] = scorecard
        super().__init__(kwargs)
