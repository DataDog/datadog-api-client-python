# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RUMTimeseriesAggregation(ModelSimple):
    """
    Aggregation operation to compute.

    :param value: Must be one of ["min", "max", "avg", "sum"].
    :type value: str
    """

    allowed_values = {
        "min",
        "max",
        "avg",
        "sum",
    }
    MIN: ClassVar["RUMTimeseriesAggregation"]
    MAX: ClassVar["RUMTimeseriesAggregation"]
    AVG: ClassVar["RUMTimeseriesAggregation"]
    SUM: ClassVar["RUMTimeseriesAggregation"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RUMTimeseriesAggregation.MIN = RUMTimeseriesAggregation("min")
RUMTimeseriesAggregation.MAX = RUMTimeseriesAggregation("max")
RUMTimeseriesAggregation.AVG = RUMTimeseriesAggregation("avg")
RUMTimeseriesAggregation.SUM = RUMTimeseriesAggregation("sum")
