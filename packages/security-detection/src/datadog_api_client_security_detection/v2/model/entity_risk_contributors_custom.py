# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_security_detection.v2.model.entity_risk_contributor import EntityRiskContributor
    from datadog_api_client_security_detection.v2.model.entity_risk_score_modifier import EntityRiskScoreModifier
    from datadog_api_client_security_detection.v2.model.entity_risk_contributor_type_stats import (
        EntityRiskContributorTypeStats,
    )


class EntityRiskContributorsCustom(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.entity_risk_contributor import EntityRiskContributor
        from datadog_api_client_security_detection.v2.model.entity_risk_score_modifier import EntityRiskScoreModifier
        from datadog_api_client_security_detection.v2.model.entity_risk_contributor_type_stats import (
            EntityRiskContributorTypeStats,
        )

        return {
            "contributors": ([EntityRiskContributor],),
            "score_modifiers": ([EntityRiskScoreModifier],),
            "stats_by_type": ([EntityRiskContributorTypeStats],),
        }

    attribute_map = {
        "contributors": "contributors",
        "score_modifiers": "score_modifiers",
        "stats_by_type": "stats_by_type",
    }

    def __init__(
        self_,
        contributors: List[EntityRiskContributor],
        stats_by_type: List[EntityRiskContributorTypeStats],
        score_modifiers: Union[List[EntityRiskScoreModifier], UnsetType] = unset,
        **kwargs,
    ):
        """
        Cloud SIEM-specific scoring data for the entity.

        :param contributors: Top contributors across all types, selected by score impact. The ``sort`` parameter controls their order. Detection-rule contributors are grouped by rule ID, rule title, and severity, so a single rule may produce multiple entries at different severities.
        :type contributors: [EntityRiskContributor]

        :param score_modifiers: Entity-level modifiers applied to the risk score.
        :type score_modifiers: [EntityRiskScoreModifier], optional

        :param stats_by_type: Per-type composition of the entity's risk score.
        :type stats_by_type: [EntityRiskContributorTypeStats]
        """
        if score_modifiers is not unset:
            kwargs["score_modifiers"] = score_modifiers
        super().__init__(kwargs)

        self_.contributors = contributors
        self_.stats_by_type = stats_by_type
