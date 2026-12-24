# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class WidgetAggregator(ModelSimple):
    """
    Widget Aggregator.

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
    MIN: ClassVar["WidgetAggregator"]
    AVG: ClassVar["WidgetAggregator"]
    SUM: ClassVar["WidgetAggregator"]
    MAX: ClassVar["WidgetAggregator"]
    LAST: ClassVar["WidgetAggregator"]
    AREA: ClassVar["WidgetAggregator"]
    L2NORM: ClassVar["WidgetAggregator"]
    PERCENTILE: ClassVar["WidgetAggregator"]
    STDDEV: ClassVar["WidgetAggregator"]
    COUNT_UNIQUE: ClassVar["WidgetAggregator"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


WidgetAggregator.MIN = WidgetAggregator("min")
WidgetAggregator.AVG = WidgetAggregator("avg")
WidgetAggregator.SUM = WidgetAggregator("sum")
WidgetAggregator.MAX = WidgetAggregator("max")
WidgetAggregator.LAST = WidgetAggregator("last")
WidgetAggregator.AREA = WidgetAggregator("area")
WidgetAggregator.L2NORM = WidgetAggregator("l2norm")
WidgetAggregator.PERCENTILE = WidgetAggregator("percentile")
WidgetAggregator.STDDEV = WidgetAggregator("stddev")
WidgetAggregator.COUNT_UNIQUE = WidgetAggregator("count_unique")
