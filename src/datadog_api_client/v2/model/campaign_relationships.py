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
    from datadog_api_client.v2.model.campaign_relationship_score import CampaignRelationshipScore
    from datadog_api_client.v2.model.campaign_relationship_policy_scope import CampaignRelationshipPolicyScope
    from datadog_api_client.v2.model.campaign_relationship_scores import CampaignRelationshipScores
    from datadog_api_client.v2.model.campaign_relationship_rules import CampaignRelationshipRules


class CampaignRelationships(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.campaign_relationship_score import CampaignRelationshipScore
        from datadog_api_client.v2.model.campaign_relationship_policy_scope import CampaignRelationshipPolicyScope
        from datadog_api_client.v2.model.campaign_relationship_scores import CampaignRelationshipScores
        from datadog_api_client.v2.model.campaign_relationship_rules import CampaignRelationshipRules

        return {
            "campaign_score": (CampaignRelationshipScore,),
            "policy_scope": (CampaignRelationshipPolicyScope,),
            "rule_scores": (CampaignRelationshipScores,),
            "rules": (CampaignRelationshipRules,),
        }

    attribute_map = {
        "campaign_score": "campaign_score",
        "policy_scope": "policy_scope",
        "rule_scores": "rule_scores",
        "rules": "rules",
    }

    def __init__(
        self_,
        campaign_score: Union[CampaignRelationshipScore, UnsetType] = unset,
        policy_scope: Union[CampaignRelationshipPolicyScope, UnsetType] = unset,
        rule_scores: Union[CampaignRelationshipScores, UnsetType] = unset,
        rules: Union[CampaignRelationshipRules, UnsetType] = unset,
        **kwargs,
    ):
        """
        Resources related to a campaign.

        :param campaign_score: The score of the campaign, returned with ``include=scores``. The resource is in ``included``.
        :type campaign_score: CampaignRelationshipScore, optional

        :param policy_scope: The policy scope of the campaign, set when the campaign has a scope. The resource is in ``included``.
        :type policy_scope: CampaignRelationshipPolicyScope, optional

        :param rule_scores: The score of each rule of the campaign that has one, returned with ``include=scores``. The resources are in ``included``.
        :type rule_scores: CampaignRelationshipScores, optional

        :param rules: The rules of the campaign.
        :type rules: CampaignRelationshipRules, optional
        """
        if campaign_score is not unset:
            kwargs["campaign_score"] = campaign_score
        if policy_scope is not unset:
            kwargs["policy_scope"] = policy_scope
        if rule_scores is not unset:
            kwargs["rule_scores"] = rule_scores
        if rules is not unset:
            kwargs["rules"] = rules
        super().__init__(kwargs)
