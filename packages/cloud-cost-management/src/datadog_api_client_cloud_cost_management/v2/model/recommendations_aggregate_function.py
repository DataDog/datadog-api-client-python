# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RecommendationsAggregateFunction(ModelSimple):
    """
    Aggregation to compute. `cardinality` counts distinct values; `pc75` to `pc99` are percentiles.

    :param value: Must be one of ["count", "cardinality", "sum", "avg", "min", "max", "median", "pc75", "pc90", "pc95", "pc98", "pc99"].
    :type value: str
    """

    allowed_values = {
        "count",
        "cardinality",
        "sum",
        "avg",
        "min",
        "max",
        "median",
        "pc75",
        "pc90",
        "pc95",
        "pc98",
        "pc99",
    }
    COUNT: ClassVar["RecommendationsAggregateFunction"]
    CARDINALITY: ClassVar["RecommendationsAggregateFunction"]
    SUM: ClassVar["RecommendationsAggregateFunction"]
    AVG: ClassVar["RecommendationsAggregateFunction"]
    MIN: ClassVar["RecommendationsAggregateFunction"]
    MAX: ClassVar["RecommendationsAggregateFunction"]
    MEDIAN: ClassVar["RecommendationsAggregateFunction"]
    PERCENTILE_75: ClassVar["RecommendationsAggregateFunction"]
    PERCENTILE_90: ClassVar["RecommendationsAggregateFunction"]
    PERCENTILE_95: ClassVar["RecommendationsAggregateFunction"]
    PERCENTILE_98: ClassVar["RecommendationsAggregateFunction"]
    PERCENTILE_99: ClassVar["RecommendationsAggregateFunction"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RecommendationsAggregateFunction.COUNT = RecommendationsAggregateFunction("count")
RecommendationsAggregateFunction.CARDINALITY = RecommendationsAggregateFunction("cardinality")
RecommendationsAggregateFunction.SUM = RecommendationsAggregateFunction("sum")
RecommendationsAggregateFunction.AVG = RecommendationsAggregateFunction("avg")
RecommendationsAggregateFunction.MIN = RecommendationsAggregateFunction("min")
RecommendationsAggregateFunction.MAX = RecommendationsAggregateFunction("max")
RecommendationsAggregateFunction.MEDIAN = RecommendationsAggregateFunction("median")
RecommendationsAggregateFunction.PERCENTILE_75 = RecommendationsAggregateFunction("pc75")
RecommendationsAggregateFunction.PERCENTILE_90 = RecommendationsAggregateFunction("pc90")
RecommendationsAggregateFunction.PERCENTILE_95 = RecommendationsAggregateFunction("pc95")
RecommendationsAggregateFunction.PERCENTILE_98 = RecommendationsAggregateFunction("pc98")
RecommendationsAggregateFunction.PERCENTILE_99 = RecommendationsAggregateFunction("pc99")
