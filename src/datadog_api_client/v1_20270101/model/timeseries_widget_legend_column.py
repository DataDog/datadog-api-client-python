# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TimeseriesWidgetLegendColumn(ModelSimple):
    """
    Timeseries Widget Legend Column.

    :param value: Must be one of ["min", "avg", "sum", "max", "value"].
    :type value: str
    """

    allowed_values = {
        "min",
        "avg",
        "sum",
        "max",
        "value",
    }
    MIN: ClassVar["TimeseriesWidgetLegendColumn"]
    AVG: ClassVar["TimeseriesWidgetLegendColumn"]
    SUM: ClassVar["TimeseriesWidgetLegendColumn"]
    MAX: ClassVar["TimeseriesWidgetLegendColumn"]
    VALUE: ClassVar["TimeseriesWidgetLegendColumn"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TimeseriesWidgetLegendColumn.MIN = TimeseriesWidgetLegendColumn("min")
TimeseriesWidgetLegendColumn.AVG = TimeseriesWidgetLegendColumn("avg")
TimeseriesWidgetLegendColumn.SUM = TimeseriesWidgetLegendColumn("sum")
TimeseriesWidgetLegendColumn.MAX = TimeseriesWidgetLegendColumn("max")
TimeseriesWidgetLegendColumn.VALUE = TimeseriesWidgetLegendColumn("value")
