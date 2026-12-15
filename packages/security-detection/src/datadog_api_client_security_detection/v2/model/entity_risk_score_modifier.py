# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_security_detection.v2.model.entity_risk_score_contribution import (
        EntityRiskScoreContribution,
    )


class EntityRiskScoreModifier(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.entity_risk_score_contribution import (
            EntityRiskScoreContribution,
        )

        return {
            "score_contribution": (EntityRiskScoreContribution,),
            "type": (str,),
        }

    attribute_map = {
        "score_contribution": "score_contribution",
        "type": "type",
    }

    def __init__(self_, score_contribution: EntityRiskScoreContribution, type: str, **kwargs):
        """
        An entity-level modifier applied to the risk score.

        :param score_contribution: How a contributor or modifier affects the risk score.
        :type score_contribution: EntityRiskScoreContribution

        :param type: The modifier type (for example, ``rule_diversity`` ).
        :type type: str
        """
        super().__init__(kwargs)

        self_.score_contribution = score_contribution
        self_.type = type
