# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_security_detection.v2.model.entity_risk_score_contribution_type import (
        EntityRiskScoreContributionType,
    )


class EntityRiskScoreContribution(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.entity_risk_score_contribution_type import (
            EntityRiskScoreContributionType,
        )

        return {
            "score_impact": (float,),
            "type": (EntityRiskScoreContributionType,),
            "value": (float,),
        }

    attribute_map = {
        "score_impact": "score_impact",
        "type": "type",
        "value": "value",
    }

    def __init__(
        self_,
        score_impact: float,
        type: EntityRiskScoreContributionType,
        value: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        How a contributor or modifier affects the risk score.

        :param score_impact: The resulting impact on the risk score.
        :type score_impact: float

        :param type: Whether the contribution is applied as points or as a multiplier.
        :type type: EntityRiskScoreContributionType

        :param value: The raw multiplier value, not its effect on the score. Only set for multiplier contributions, and never for the ``rule_diversity`` modifier.
        :type value: float, optional
        """
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)

        self_.score_impact = score_impact
        self_.type = type
