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
    from datadog_api_client.v2.model.outcome_relationship_entity import OutcomeRelationshipEntity
    from datadog_api_client.v2.model.relationship_to_outcome import RelationshipToOutcome
    from datadog_api_client.v2.model.relationship_to_rule_data import RelationshipToRuleData


class RuleOutcomeRelationships(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.outcome_relationship_entity import OutcomeRelationshipEntity
        from datadog_api_client.v2.model.relationship_to_outcome import RelationshipToOutcome
        from datadog_api_client.v2.model.relationship_to_rule_data import RelationshipToRuleData

        return {
            "entity": (OutcomeRelationshipEntity,),
            "rule": (RelationshipToOutcome,),
            "scorecard": (RelationshipToRuleData,),
        }

    attribute_map = {
        "entity": "entity",
        "rule": "rule",
        "scorecard": "scorecard",
    }

    def __init__(
        self_,
        entity: Union[OutcomeRelationshipEntity, UnsetType] = unset,
        rule: Union[RelationshipToOutcome, UnsetType] = unset,
        scorecard: Union[RelationshipToRuleData, UnsetType] = unset,
        **kwargs,
    ):
        """
        The JSON:API relationships of an outcome.

        :param entity: The entity of the outcome. With ``include=entity`` , the entity is in ``included``.
        :type entity: OutcomeRelationshipEntity, optional

        :param rule: The JSON:API relationship to a scorecard outcome.
        :type rule: RelationshipToOutcome, optional

        :param scorecard: Relationship data for a rule.
        :type scorecard: RelationshipToRuleData, optional
        """
        if entity is not unset:
            kwargs["entity"] = entity
        if rule is not unset:
            kwargs["rule"] = rule
        if scorecard is not unset:
            kwargs["scorecard"] = scorecard
        super().__init__(kwargs)
