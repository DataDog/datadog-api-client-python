# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class FormulaAndFunctionMetricAggregation(ModelSimple):
    """
    Formula And Function Metric Aggregation.

    :param value: Must be one of ["min", "avg", "sum", "max", "last", "area", "l2norm", "percentile", "stddev", "count_unique"].
    :type value: str
    """

    allowed_values = {
        "min",
        "avg",
        "sum",
        "max",
        "last",
        "area",
        "l2norm",
        "percentile",
        "stddev",
        "count_unique",
    }
    MIN: ClassVar["FormulaAndFunctionMetricAggregation"]
    AVG: ClassVar["FormulaAndFunctionMetricAggregation"]
    SUM: ClassVar["FormulaAndFunctionMetricAggregation"]
    MAX: ClassVar["FormulaAndFunctionMetricAggregation"]
    LAST: ClassVar["FormulaAndFunctionMetricAggregation"]
    AREA: ClassVar["FormulaAndFunctionMetricAggregation"]
    L2NORM: ClassVar["FormulaAndFunctionMetricAggregation"]
    PERCENTILE: ClassVar["FormulaAndFunctionMetricAggregation"]
    STDDEV: ClassVar["FormulaAndFunctionMetricAggregation"]
    COUNT_UNIQUE: ClassVar["FormulaAndFunctionMetricAggregation"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


FormulaAndFunctionMetricAggregation.MIN = FormulaAndFunctionMetricAggregation("min")
FormulaAndFunctionMetricAggregation.AVG = FormulaAndFunctionMetricAggregation("avg")
FormulaAndFunctionMetricAggregation.SUM = FormulaAndFunctionMetricAggregation("sum")
FormulaAndFunctionMetricAggregation.MAX = FormulaAndFunctionMetricAggregation("max")
FormulaAndFunctionMetricAggregation.LAST = FormulaAndFunctionMetricAggregation("last")
FormulaAndFunctionMetricAggregation.AREA = FormulaAndFunctionMetricAggregation("area")
FormulaAndFunctionMetricAggregation.L2NORM = FormulaAndFunctionMetricAggregation("l2norm")
FormulaAndFunctionMetricAggregation.PERCENTILE = FormulaAndFunctionMetricAggregation("percentile")
FormulaAndFunctionMetricAggregation.STDDEV = FormulaAndFunctionMetricAggregation("stddev")
FormulaAndFunctionMetricAggregation.COUNT_UNIQUE = FormulaAndFunctionMetricAggregation("count_unique")
