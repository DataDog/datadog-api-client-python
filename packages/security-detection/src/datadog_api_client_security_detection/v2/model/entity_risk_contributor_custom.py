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
    from datadog_api_client_security_detection.v2.model.entity_risk_score_contribution import (
        EntityRiskScoreContribution,
    )


class EntityRiskContributorCustom(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.entity_risk_score_contribution import (
            EntityRiskScoreContribution,
        )

        return {
            "counted_firings": (int,),
            "log_sources": ([str],),
            "score_contribution": (EntityRiskScoreContribution,),
            "total_firings": (int,),
        }

    attribute_map = {
        "counted_firings": "counted_firings",
        "log_sources": "log_sources",
        "score_contribution": "score_contribution",
        "total_firings": "total_firings",
    }

    def __init__(
        self_,
        score_contribution: EntityRiskScoreContribution,
        counted_firings: Union[int, UnsetType] = unset,
        log_sources: Union[List[str], UnsetType] = unset,
        total_firings: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        Cloud SIEM-specific scoring fields for a single contributor.

        :param counted_firings: Number of firings that counted toward the score. Only set for detection-rule contributors.
        :type counted_firings: int, optional

        :param log_sources: Log sources evaluated by the detection rule. Only set for detection-rule contributors.
        :type log_sources: [str], optional

        :param score_contribution: How a contributor or modifier affects the risk score.
        :type score_contribution: EntityRiskScoreContribution

        :param total_firings: Total number of times the rule fired. Only set for detection-rule contributors.
        :type total_firings: int, optional
        """
        if counted_firings is not unset:
            kwargs["counted_firings"] = counted_firings
        if log_sources is not unset:
            kwargs["log_sources"] = log_sources
        if total_firings is not unset:
            kwargs["total_firings"] = total_firings
        super().__init__(kwargs)

        self_.score_contribution = score_contribution
