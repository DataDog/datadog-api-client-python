# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RecommendationsAggregateComputeType(ModelSimple):
    """
    `total` returns one value per bucket. `timeseries` returns one point per `interval`. Defaults to
        `timeseries` when the time range holds more than one generation or `interval` is set, and to
        `total` otherwise.

    :param value: Must be one of ["total", "timeseries"].
    :type value: str
    """

    allowed_values = {
        "total",
        "timeseries",
    }
    TOTAL: ClassVar["RecommendationsAggregateComputeType"]
    TIMESERIES: ClassVar["RecommendationsAggregateComputeType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RecommendationsAggregateComputeType.TOTAL = RecommendationsAggregateComputeType("total")
RecommendationsAggregateComputeType.TIMESERIES = RecommendationsAggregateComputeType("timeseries")
