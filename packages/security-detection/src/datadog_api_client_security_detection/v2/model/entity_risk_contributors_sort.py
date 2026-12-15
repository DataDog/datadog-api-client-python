# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class EntityRiskContributorsSort(ModelSimple):
    """
    Sort key for the returned contributors. Add a `-` prefix to sort in descending order.

    :param value: If omitted defaults to "-score_contribution.score_impact". Must be one of ["score_contribution.score_impact", "-score_contribution.score_impact", "last_seen_at", "-last_seen_at", "severity", "-severity"].
    :type value: str
    """

    allowed_values = {
        "score_contribution.score_impact",
        "-score_contribution.score_impact",
        "last_seen_at",
        "-last_seen_at",
        "severity",
        "-severity",
    }
    SCORE_IMPACT_ASCENDING: ClassVar["EntityRiskContributorsSort"]
    SCORE_IMPACT_DESCENDING: ClassVar["EntityRiskContributorsSort"]
    LAST_SEEN_AT_ASCENDING: ClassVar["EntityRiskContributorsSort"]
    LAST_SEEN_AT_DESCENDING: ClassVar["EntityRiskContributorsSort"]
    SEVERITY_ASCENDING: ClassVar["EntityRiskContributorsSort"]
    SEVERITY_DESCENDING: ClassVar["EntityRiskContributorsSort"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


EntityRiskContributorsSort.SCORE_IMPACT_ASCENDING = EntityRiskContributorsSort("score_contribution.score_impact")
EntityRiskContributorsSort.SCORE_IMPACT_DESCENDING = EntityRiskContributorsSort("-score_contribution.score_impact")
EntityRiskContributorsSort.LAST_SEEN_AT_ASCENDING = EntityRiskContributorsSort("last_seen_at")
EntityRiskContributorsSort.LAST_SEEN_AT_DESCENDING = EntityRiskContributorsSort("-last_seen_at")
EntityRiskContributorsSort.SEVERITY_ASCENDING = EntityRiskContributorsSort("severity")
EntityRiskContributorsSort.SEVERITY_DESCENDING = EntityRiskContributorsSort("-severity")
