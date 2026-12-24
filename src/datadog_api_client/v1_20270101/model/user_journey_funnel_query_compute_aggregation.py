# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class UserJourneyFunnelQueryComputeAggregation(ModelSimple):
    """
    User Journey Funnel Query Compute Aggregation.

    :param value: Must be one of ["cardinality", "count"].
    :type value: str
    """

    allowed_values = {
        "cardinality",
        "count",
    }
    CARDINALITY: ClassVar["UserJourneyFunnelQueryComputeAggregation"]
    COUNT: ClassVar["UserJourneyFunnelQueryComputeAggregation"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


UserJourneyFunnelQueryComputeAggregation.CARDINALITY = UserJourneyFunnelQueryComputeAggregation("cardinality")
UserJourneyFunnelQueryComputeAggregation.COUNT = UserJourneyFunnelQueryComputeAggregation("count")
