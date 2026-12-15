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
    from datadog_api_client_security_detection.v2.model.entity_risk_contributor_stats_element_type import (
        EntityRiskContributorStatsElementType,
    )


class EntityRiskContributorTypeStats(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.entity_risk_contributor_stats_element_type import (
            EntityRiskContributorStatsElementType,
        )

        return {
            "count": (int,),
            "element_type": (EntityRiskContributorStatsElementType,),
            "risk_score": (float,),
            "rule_count": (int,),
        }

    attribute_map = {
        "count": "count",
        "element_type": "element_type",
        "risk_score": "risk_score",
        "rule_count": "rule_count",
    }

    def __init__(
        self_,
        count: int,
        element_type: EntityRiskContributorStatsElementType,
        risk_score: float,
        rule_count: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        Aggregated statistics for one contributor type.

        :param count: Number of elements counted for this type. For ``signals`` this is the number of signal firings.
        :type count: int

        :param element_type: The contributor type these statistics describe.
        :type element_type: EntityRiskContributorStatsElementType

        :param risk_score: Total risk score contributed by this type.
        :type risk_score: float

        :param rule_count: Number of distinct detection rules. Only set when ``element_type`` is ``signals``.
        :type rule_count: int, optional
        """
        if rule_count is not unset:
            kwargs["rule_count"] = rule_count
        super().__init__(kwargs)

        self_.count = count
        self_.element_type = element_type
        self_.risk_score = risk_score
