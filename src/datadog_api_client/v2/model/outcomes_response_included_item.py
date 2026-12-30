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
    from datadog_api_client.v2.model.outcomes_response_included_rule_attributes import (
        OutcomesResponseIncludedRuleAttributes,
    )
    from datadog_api_client.v2.model.outcome_included_rule_relationships import OutcomeIncludedRuleRelationships
    from datadog_api_client.v2.model.rule_type import RuleType


class OutcomesResponseIncludedItem(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.outcomes_response_included_rule_attributes import (
            OutcomesResponseIncludedRuleAttributes,
        )
        from datadog_api_client.v2.model.outcome_included_rule_relationships import OutcomeIncludedRuleRelationships
        from datadog_api_client.v2.model.rule_type import RuleType

        return {
            "attributes": (OutcomesResponseIncludedRuleAttributes,),
            "id": (str,),
            "relationships": (OutcomeIncludedRuleRelationships,),
            "type": (RuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: RuleType,
        attributes: Union[OutcomesResponseIncludedRuleAttributes, UnsetType] = unset,
        relationships: Union[OutcomeIncludedRuleRelationships, UnsetType] = unset,
        **kwargs,
    ):
        """
        The rule of an outcome, returned with ``include=rule``.

        :param attributes: Details of a rule.
        :type attributes: OutcomesResponseIncludedRuleAttributes, optional

        :param id: The unique ID for a scorecard rule.
        :type id: str

        :param relationships: Resources related to the included rule.
        :type relationships: OutcomeIncludedRuleRelationships, optional

        :param type: The JSON:API type for scorecard rules.
        :type type: RuleType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if relationships is not unset:
            kwargs["relationships"] = relationships
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
