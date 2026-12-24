# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class HeatGridSortAggregation(ModelSimple):
    """
    Heat Grid Sort Aggregation.

    :param value: Must be one of ["min", "avg", "sum", "max"].
    :type value: str
    """

    allowed_values = {
        "min",
        "avg",
        "sum",
        "max",
    }
    MIN: ClassVar["HeatGridSortAggregation"]
    AVG: ClassVar["HeatGridSortAggregation"]
    SUM: ClassVar["HeatGridSortAggregation"]
    MAX: ClassVar["HeatGridSortAggregation"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


HeatGridSortAggregation.MIN = HeatGridSortAggregation("min")
HeatGridSortAggregation.AVG = HeatGridSortAggregation("avg")
HeatGridSortAggregation.SUM = HeatGridSortAggregation("sum")
HeatGridSortAggregation.MAX = HeatGridSortAggregation("max")
